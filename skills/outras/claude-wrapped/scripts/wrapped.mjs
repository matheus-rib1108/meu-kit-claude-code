#!/usr/bin/env node
// Claude Wrapped: lê o histórico local do Claude Code (~/.claude/projects) e gera uma
// retrospectiva do ano em formato de stories (um HTML só, sem enviar nada para fora).
// Uso: node wrapped.mjs [--year 2026] [--out <pasta>] [--no-open]
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import readline from 'node:readline';
import { execFile } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const args = process.argv.slice(2);
const arg = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const YEAR = String(arg('--year', new Date().getFullYear()));
const OUT = arg('--out', path.join(os.homedir(), 'claude-wrapped'));
const ROOT = arg('--projects', path.join(os.homedir(), '.claude', 'projects'));
const GAP_MS = 5 * 60 * 1000; // pausas maiores que 5 min não contam como tempo ativo

function* walk(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) yield* walk(p);
    else if (e.name.endsWith('.jsonl')) yield p;
  }
}

const inc = (o, k, n = 1) => { if (k) o[k] = (o[k] || 0) + n; };
const S = {
  sessions: new Set(), prompts: 0, promptLens: [], seenMsg: new Set(), seenTool: new Set(),
  tok: { input: 0, output: 0, cacheWrite: 0, cacheRead: 0 },
  models: {}, skills: {}, tools: {}, agents: {}, projects: {},
  days: {}, hours: Array(24).fill(0), weekday: Array(7).fill(0), months: Array(12).fill(0),
  activeMs: 0, sessionMs: {}, titles: {}, firstTs: null, lastTs: null, subagentFiles: 0,
};

function projectName(cwd) {
  if (!cwd) return null;
  const base = cwd.split(/[\\/]/).filter(Boolean).pop();
  if (/scratch|^[0-9a-f-]{20,}$/i.test(cwd) || /Temp/i.test(cwd)) return null;
  return base;
}

function promptText(msg) {
  const c = msg?.content;
  if (typeof c === 'string') return c;
  if (Array.isArray(c)) {
    if (c.some(x => x?.type === 'tool_result')) return null;
    return c.filter(x => x?.type === 'text').map(x => x.text).join('\n');
  }
  return null;
}

async function readFile(file) {
  const isSub = /[\\/]subagents[\\/]/.test(file);
  if (isSub) S.subagentFiles++;
  const sid = path.basename(file, '.jsonl');
  let last = null;
  const rl = readline.createInterface({ input: fs.createReadStream(file, { encoding: 'utf8' }), crlfDelay: Infinity });
  for await (const line of rl) {
    const tm = line.match(/"timestamp":"(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d):(\d\d)(?:\.\d+)?Z"/);
    if (!tm || tm[1] !== YEAR) continue;
    const ts = Date.UTC(+tm[1], +tm[2] - 1, +tm[3], +tm[4], +tm[5], +tm[6]);
    if (!isSub) {
      if (last !== null && ts - last > 0 && ts - last < GAP_MS) { S.activeMs += ts - last; inc(S.sessionMs, sid, ts - last); }
      last = ts;
    }
    // no JSON cru o caminho vem com \\ e a quebra de linha como \n literal
    const sk = line.match(/Base directory for this skill: ([^"]+?)(?:\\r)?\\n/);
    if (sk) inc(S.skills, sk[1].split(/(?:\\\\|\/)+/).filter(Boolean).pop());
    const isAsst = line.includes('"type":"assistant"');
    const isUser = !isAsst && line.includes('"type":"user"');
    const isTitle = line.includes('"type":"custom-title"');
    if (!isAsst && !isUser && !isTitle) continue;
    if (isUser && line.length > 300_000) continue; // resultados enormes (imagens) não são prompts
    let o; try { o = JSON.parse(line); } catch { continue; }
    if (isTitle) { if (o.customTitle) S.titles[sid] = o.customTitle; continue; }
    if (o.type === 'assistant') {
      const m = o.message || {};
      const key = m.id || o.uuid;
      for (const b of m.content || []) {
        if (b?.type !== 'tool_use' || S.seenTool.has(b.id)) continue;
        S.seenTool.add(b.id);
        const mcp = b.name.match(/^mcp__(.+?)__/);
        inc(S.tools, mcp ? 'mcp:' + mcp[1] : b.name);
        if ((b.name === 'Agent' || b.name === 'Task') && b.input) inc(S.agents, b.input.subagent_type || 'general-purpose');
      }
      if (S.seenMsg.has(key)) continue; // a mesma resposta aparece em várias linhas: tokens contam uma vez
      S.seenMsg.add(key);
      const u = m.usage || {};
      S.tok.input += u.input_tokens || 0; S.tok.output += u.output_tokens || 0;
      S.tok.cacheWrite += u.cache_creation_input_tokens || 0; S.tok.cacheRead += u.cache_read_input_tokens || 0;
      if (m.model && !m.model.startsWith('<')) inc(S.models, m.model);
    } else if (o.type === 'user' && !o.isSidechain && !o.isMeta && !isSub) {
      const t = promptText(o.message);
      if (!t || !t.trim()) continue;
      const cmd = t.match(/<command-name>\/?([^<\s]+)<\/command-name>/);
      if (/^\s*<(local-command|system-reminder|task-notification|command-message|bash-)/.test(t) && !cmd) continue;
      S.prompts++; S.promptLens.push(t.length); S.sessions.add(sid);
      inc(S.projects, projectName(o.cwd));
      const d = new Date(ts); // hora local do PC
      const day = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
      inc(S.days, day); S.hours[d.getHours()]++; S.weekday[d.getDay()]++; S.months[d.getMonth()]++;
      if (!S.firstTs || ts < S.firstTs) S.firstTs = ts;
      if (!S.lastTs || ts > S.lastTs) S.lastTs = ts;
    }
  }
}

const TOOL_NAMES = { Bash: 'Terminal (Bash)', PowerShell: 'Terminal (PowerShell)', Read: 'Ler arquivos', Edit: 'Editar código', Write: 'Criar arquivos', Grep: 'Buscar no código', Glob: 'Achar arquivos', WebSearch: 'Pesquisa na web', WebFetch: 'Abrir páginas', Agent: 'Subagentes', Task: 'Subagentes', Skill: 'Skills', TodoWrite: 'Lista de tarefas' };
const MCP_NAMES = { 'claude-in-chrome': 'Chrome', 'computer-use': 'Controle do PC', 'Claude_Browser': 'Navegador do app', 'ccd_session': 'Sessões do app', 'scheduled-tasks': 'Tarefas agendadas' };
function toolLabel(k) {
  if (k.startsWith('mcp:')) { const s = k.slice(4); return MCP_NAMES[s] || (/^[0-9a-f-]{30,}$/.test(s) ? 'Conector' : s.replace(/^plugin_[^_]+_/, '').replace(/[-_]/g, ' ')); }
  return TOOL_NAMES[k] || k;
}
const top = (o, n) => Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, n);

function streak(days) {
  const ks = Object.keys(days).sort(); let best = 0, cur = 0, prev = null, bestEnd = null;
  for (const k of ks) {
    const t = Date.parse(k + 'T12:00:00Z');
    cur = prev !== null && t - prev === 864e5 ? cur + 1 : 1; prev = t;
    if (cur > best) { best = cur; bestEnd = k; }
  }
  return { best, end: bestEnd };
}

// 12 personalidades: cada uma recebe uma nota de 0 a ~1 a partir dos números; vence a maior.
function personality(x) {
  const P = [
    ['Coruja da Madrugada', 'Seu melhor código nasce quando a cidade dorme.', x.nightShare / 0.30],
    ['Maestro de Agentes', 'Você não faz: você rege uma orquestra de subagentes.', x.agentsPerSession / 1.5],
    ['Colecionador de Skills', 'Para cada problema, uma skill. Para cada skill, um problema.', x.distinctSkills / 40],
    ['Maratonista', 'Sessões longas, foco de monge, café frio do lado.', x.avgSessionMin / 90],
    ['Metralhadora de Prompts', 'Mensagem curta, rápida, outra, mais outra. Vai, vai, vai.', (x.promptsPerDay / 60) * (x.avgPromptChars < 120 ? 1 : 0.6)],
    ['Arquiteto Paciente', 'Pensa antes, escreve o briefing completo, recebe o projeto pronto.', x.avgPromptChars / 400],
    ['Explorador Multiprojeto', 'Dez abas abertas, dez ideias rodando, todas ao mesmo tempo.', x.projects / 25],
    ['Operário Constante', 'Nem sol, nem feriado: o commit sai todo dia.', x.streak / 30],
    ['Guerreiro de Fim de Semana', 'Segunda a sexta é ensaio. O show é no sábado.', x.weekendShare / 0.40],
    ['Pesquisador Insaciável', 'Antes de construir, você lê a internet inteira.', x.webShare / 0.08],
    ['Mestre do Terminal', 'Se dá para fazer num comando, você faz num comando.', x.bashShare / 0.35],
    ['Visionário de Produto', 'Muitos dias, muitos projetos, uma ideia nova por semana.', (x.activeDays / 150) * 0.9],
  ];
  const ranked = P.map(([name, line, s]) => ({ name, line, score: Math.min(+s || 0, 3) })).sort((a, b) => b.score - a.score);
  return { winner: ranked[0], runnerUp: ranked[1], all: ranked.map(r => r.name) };
}

async function main() {
  if (!fs.existsSync(ROOT)) { console.error('Não achei o histórico em ' + ROOT); process.exit(1); }
  const files = [...walk(ROOT)];
  let i = 0;
  for (const f of files) {
    await readFile(f);
    if (++i % 200 === 0) process.stderr.write(`  lendo ${i}/${files.length} arquivos…\n`);
  }
  if (!S.prompts) { console.error(`Nenhuma conversa encontrada em ${YEAR}.`); process.exit(1); }

  const totalTokens = S.tok.input + S.tok.output + S.tok.cacheWrite + S.tok.cacheRead;
  const toolTotal = Object.values(S.tools).reduce((a, b) => a + b, 0) || 1;
  const nSessions = S.sessions.size;
  const activeDays = Object.keys(S.days).length;
  const st = streak(S.days);
  const sessMins = Object.values(S.sessionMs).map(ms => ms / 60000).filter(m => m > 1);
  const longest = top(S.sessionMs, 1)[0];
  const x = {
    nightShare: S.hours.slice(0, 5).reduce((a, b) => a + b, 0) / S.prompts,
    agentsPerSession: Object.values(S.agents).reduce((a, b) => a + b, 0) / nSessions,
    distinctSkills: Object.keys(S.skills).length,
    avgSessionMin: sessMins.reduce((a, b) => a + b, 0) / (sessMins.length || 1),
    promptsPerDay: S.prompts / activeDays,
    avgPromptChars: S.promptLens.sort((a, b) => a - b)[S.promptLens.length >> 1], // mediana: textos colados não distorcem
    projects: Object.keys(S.projects).length,
    streak: st.best,
    weekendShare: (S.weekday[0] + S.weekday[6]) / S.prompts,
    webShare: ((S.tools.WebSearch || 0) + (S.tools.WebFetch || 0)) / toolTotal,
    bashShare: ((S.tools.Bash || 0) + (S.tools.PowerShell || 0)) / toolTotal,
    activeDays,
  };
  const busiestDay = top(S.days, 1)[0];
  const data = {
    year: YEAR, generatedAt: new Date().toISOString(),
    totalTokens, tok: S.tok,
    sessions: nSessions, prompts: S.prompts, subagentRuns: S.subagentFiles,
    activeHours: S.activeMs / 3.6e6, activeDays, streak: st,
    busiestDay, months: S.months, hours: S.hours, weekday: S.weekday,
    topSkills: top(S.skills, 8), distinctSkills: x.distinctSkills,
    topTools: top(S.tools, 6).map(([k, v]) => [toolLabel(k), v]), topAgents: top(S.agents, 5),
    models: top(S.models, 5), topProjects: top(S.projects, 5),
    longestSession: longest ? { title: S.titles[longest[0]] || null, hours: longest[1] / 3.6e6 } : null,
    firstDay: S.firstTs ? new Date(S.firstTs).toISOString() : null,
    avgPromptChars: Math.round(x.avgPromptChars),
    metrics: x, personality: personality(x),
  };

  fs.mkdirSync(OUT, { recursive: true });
  const tpl = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), 'template.html'), 'utf8');
  const html = tpl.replace('__DATA__', JSON.stringify(data).replace(/</g, '\\u003c'));
  const outFile = path.join(OUT, `claude-wrapped-${YEAR}.html`);
  fs.writeFileSync(outFile, html);
  fs.writeFileSync(path.join(OUT, `claude-wrapped-${YEAR}.json`), JSON.stringify(data, null, 2));
  console.log(`\nClaude Wrapped ${YEAR}`);
  console.log(`  tokens: ${(totalTokens / 1e9).toFixed(2)} bi · conversas: ${nSessions} · mensagens: ${S.prompts}`);
  console.log(`  horas ativas: ${data.activeHours.toFixed(0)} · dias: ${activeDays} · sequência: ${st.best}`);
  console.log(`  personalidade: ${data.personality.winner.name}`);
  console.log(`  arquivo: ${outFile}`);
  if (!args.includes('--no-open')) {
    const opener = process.platform === 'win32' ? ['cmd', ['/c', 'start', '', outFile]] : process.platform === 'darwin' ? ['open', [outFile]] : ['xdg-open', [outFile]];
    execFile(opener[0], opener[1], () => {});
  }
}

main();
