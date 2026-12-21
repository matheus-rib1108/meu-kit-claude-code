<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Meu kit do Claude Code: {{N_SKILLS}} skills, {{N_AGENTES}} agentes, {{N_PLUGINS}} plugins e {{N_MCP}} conectores MCP. Instale em 1 comando." width="100%">
</picture>

{{BADGES}}

Tudo o que eu uso no [Claude Code](https://claude.com/claude-code), num lugar só: **{{N_SKILLS}} skills**,
**{{N_AGENTES}} agentes**, **{{N_PLUGINS}} plugins**, **{{N_MCP}} conectores MCP** (sem nenhuma chave), os hooks,
o que está ativado na [minha conta claude.ai](#minha-conta-claudeai) e o meu `CLAUDE.md` com a tabela
"pedido → quem faz", que diz ao Claude qual agente ou skill usar em cada pedido.

<p align="center">
  <a href="#no-claudeai-ou-no-app-do-claude-sem-programar"><b>Usar no claude.ai / app</b></a> ·
  <a href="#no-claude-code-tudo-de-uma-vez"><b>Instalar no Claude Code</b></a> ·
  <a href="#todas-as-skills">Ver as skills</a> ·
  <a href="#avalie-e-sugira">⭐ Avaliar e sugerir</a>
</p>

## Como é usar

<img src="assets/demo.svg" alt="Exemplo: você pede um cardápio digital para uma pizzaria; o Claude escolhe sozinho as skills cardapio-digital, hallmark, legal-compliance e site-fortress; a página fica pronta para você conferir e publicar." width="100%">

1. **Você pede em português**, do jeito que falaria com alguém: "faz um site para um salão", "corrige minha redação",
   "deixa meu site seguro".
2. **O `CLAUDE.md` decide quem faz.** Ele tem uma tabela "pedido → quem faz" que aponta a skill ou o agente certo
   para cada tipo de pedido, então você não precisa decorar nome de skill.
3. **As skills fazem o trabalho do jeito certo** (sem "cara de IA", com LGPD, com teste de segurança) e
   **nada é publicado, enviado ou comprado sem o seu ok.**

## Estado do kit

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/painel-dark.svg">
  <img src="assets/painel-light.svg" alt="Painel do kit: totais, skills por área e última atualização em {{DATA}}." width="100%">
</picture>

O repositório se atualiza sozinho. Quando eu adiciono, mudo ou removo uma skill, agente, plugin, conector, hook
ou configuração no meu PC, isto acontece:

```mermaid
flowchart LR
  A["Mudo algo no meu PC<br/>(skill, agente, plugin, MCP, hook)"] --> B["Vigia percebe<br/>e espera 2 min"]
  B --> C["sync-kit.ps1<br/>copia e refaz o README"]
  C --> D{"Gitleaks + busca de<br/>dados pessoais + termos privados"}
  D -- limpo --> E["Commit + push<br/>+ CHANGELOG"]
  D -- achou algo --> F["Não publica<br/>e me avisa no Windows"]
```

O que mudou em cada atualização fica no [`CHANGELOG.md`](CHANGELOG.md). **Última mudança:** {{DATA}}

> Skills de terceiros estão aqui com a licença original (arquivo `LICENSE` e `FONTE.md` em cada pasta).

## Instalar

### No claude.ai ou no app do Claude (sem programar)

<p align="center">
  <a href="https://github.com/{{OWNER}}/{{REPO}}/releases/download/skills/todas-as-skills.zip"><b>⬇ Baixar todas as skills (.zip)</b></a> ·
  <a href="#todas-as-skills">Escolher uma skill</a> ·
  <a href="#avalie-e-sugira">⭐ Avaliar</a>
</p>

1. Na [tabela de skills](#todas-as-skills), clique em **.zip** na linha da skill que você quer.
2. No Claude: **Configurações → Capacidades → Skills → Enviar skill** e escolha o arquivo baixado. **Não descompacte.**
3. Pronto. Peça normalmente, em português: o Claude abre a skill sozinho quando o pedido combina.

No claude.ai cada .zip é **uma** skill. O `todas-as-skills.zip` serve para o Claude Code ou para descompactar e escolher.
Os .zip se refazem sozinhos a cada mudança no kit.

### No Claude Code: tudo de uma vez

Windows (PowerShell):

```powershell
git clone https://github.com/{{OWNER}}/{{REPO}}.git
cd {{REPO}}
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Mac / Linux:

```bash
git clone https://github.com/{{OWNER}}/{{REPO}}.git
cd {{REPO}}
sh install.sh
```

O instalador copia as skills para `~/.claude/skills`, os agentes para `~/.claude/agents` e mostra os comandos
dos plugins. **Não apaga nada**: se uma skill ou um agente com o mesmo nome já existe, ele pula (use `-Force` /
`--force` para sobrescrever). Para testar sem mexer na sua pasta: `install.ps1 -Destino C:\pasta\de\teste`.

O `CLAUDE.md` e o `.mcp.json` não são instalados sozinhos, porque você provavelmente já tem os seus:
copie à mão o que quiser de [`CLAUDE.md`](CLAUDE.md) e [`mcp/.mcp.json`](mcp/.mcp.json).

### No Claude Code: só uma skill

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Skill site-fortress
```

```bash
sh install.sh --skill site-fortress
```

Ou copie a pasta `skills/<área>/<nome>` para `~/.claude/skills/<nome>`.

### Plugins

Dentro do Claude Code:

```
/plugin marketplace add anthropics/claude-plugins-official
/plugin install context7@claude-plugins-official
```

A lista completa, com o comando de cada um, está na tabela de plugins abaixo e em [`plugins/plugins.json`](plugins/plugins.json).
Plugins oficiais não são copiados para cá: só a lista.

## Exemplos de pedidos por área

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/areas-dark.svg">
  <img src="assets/areas-light.svg" alt="O que dá para pedir: um exemplo de pedido e a skill que atende, em 8 áreas." width="100%">
</picture>

Mais exemplos:

| Área | Peça assim |
|---|---|
| Sites e design | "Faz um site para uma barbearia que não pareça feito por IA" · "Escolhe paleta e fontes para uma pizzaria" |
| Marketing e vendas | "Reescreve o texto da página inicial" · "Escreve a primeira mensagem de WhatsApp para oferecer um cardápio digital" |
| Método de trabalho | "Planeja antes de mexer" · "Acha a causa desse bug" · "Responde curto (caveman)" |
| Segurança e lei | "Deixa meu site seguro antes de publicar" · "Escreve a política de privacidade e o banner de cookies (LGPD)" |
| Publicar e banco | "Quanto custa colocar esse site no ar?" · "Publica na Vercel" · "Cria o banco no Neon" |
| Produtividade e PC | "Salva essa página no meu Obsidian" · "O que tá acontecendo na outra conversa?" |
| Vídeo, foto e música | "Faz um Reels de 15 s com essas fotos" · "Tira o fundo dessa foto" · "Escreve um jingle" |
| Estudos | "Corrige minha redação do ENEM" · "Formata meu trabalho na ABNT" · "Resolve essa questão passo a passo" |
| Criar skills | "Cria um agente que me ajuda a estudar" · "Procura skills de Excel e instala as seguras" |
| Atualizar este kit | "Atualiza meu kit no GitHub" (skill `kit-sync`) |

## Alternativas grátis a ferramentas pagas

Ferramentas que aparecem muito em vídeos mas pedem conta, chave ou assinatura, e o que fazer no lugar sem pagar:

| Em vez de | Use | Como |
|---|---|---|
| Strix (pentest com IA, pede chave) | `site-fortress` + `dast-zap` + `dast-nuclei` | Ataca só o seu site, parte por parte, e corrige o que achar |
| 21st.dev Magic (catálogo de componentes, pede chave) | `componentes-ui` | Busca e instala componentes grátis do shadcn/ui, Magic UI e Aceternity, mais logos do SVGL |
| Firecrawl (raspar sites, pede chave) | `raspar-site` + `defuddle` | Várias páginas de um site viram Markdown, respeitando o robots.txt |
| PostHog (analytics) | `analytics-gratis` | Vercel Analytics + Speed Insights ou Umami, sem cookie |
| Perplexity (pesquisa) | `deep-research` | Vários agentes pesquisam em paralelo e citam as fontes |
| Composio (conectar apps) | conectores MCP (`/mcp`) | Cada app com o conector oficial, sem um intermediário com acesso a tudo |
| Higgsfield (vídeo com IA, pago) | `video-maker` + HyperFrames | Vídeo montado com código e as suas fotos e vídeos. Não gera cena do zero com IA. |

<a id="todas-as-skills"></a>

## Skills ({{N_SKILLS}}: {{N_COPIA}} copiadas, o resto só com link)
{{TABELA_SKILLS}}

### Só o link (sem licença que permita copiar)

{{SO_LINK}}

## Agentes ({{N_AGENTES}})

Ficam em [`agents/`](agents) e vão para `~/.claude/agents`. Fonte: [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) · MIT.

{{TABELA_AGENTES}}

## Plugins ({{N_PLUGINS}})

{{TABELA_PLUGINS}}

## Conectores MCP ({{N_MCP}}, [`mcp/.mcp.json`](mcp/.mcp.json))

Sem nenhuma chave: cada um pede login na primeira vez (`/mcp` no Claude Code).

{{TABELA_MCP}}

## Hooks e barra de status

Só o evento e o que faz (o comando completo fica no meu PC).

{{TABELA_HOOKS}}

## Minha conta claude.ai

{{CONTA}}

## Como o kit se atualiza sozinho

1. Um vigia (`kit-watch.ps1`, escondido, inicia com o Windows) observa `~/.claude/skills`, `agents`, `commands`,
   `settings.json`, a lista de plugins instalados, a lista de MCPs do `~/.claude.json` e o `.mcp.json` dos projetos.
   Quando algo muda, espera 2 minutos sem novas mudanças e roda o `sync-kit.ps1`.
2. `sync-kit.ps1` copia tudo para cá, registra no `CHANGELOG.md` o que entrou, mudou ou saiu e refaz este README.
3. Roda o [Gitleaks](https://github.com/gitleaks/gitleaks) e uma busca por e-mail, telefone, CPF e nomes que não podem sair.
4. Só se estiver tudo limpo e algo tiver mudado, faz o commit `Atualiza kit: <o que mudou>` e o push.
   Se achar algo suspeito, não publica, grava o aviso em `sync-kit.log` (que fica só no meu PC) e mostra uma notificação.

Reservas: hook `SessionEnd` ao fechar cada conversa, tarefa diária às 21h e o pedido "atualiza meu kit no GitHub".

## Quem fez

Kit feito por **Matheus Ribeiro**, desenvolvedor web em Umuarama-PR e fundador da
**[Syntaxis Tech](https://www.syntaxistech.com.br/syntaxis/)** (sites, apps e automações com IA para negócios).

- 🌐 [Site da Syntaxis Tech](https://www.syntaxistech.com.br/syntaxis/)
- 🗂️ [Portfólio](https://matheus-sites.vercel.app/portfolio/)
- 👤 [Meu perfil no GitHub](https://github.com/matheus-rib1108)
- 💼 [LinkedIn](https://www.linkedin.com/in/matheusribdev)
- 📸 [Instagram](https://www.instagram.com/matheusribdev)
- 𝕏 [X / Twitter](https://x.com/matheusribdev)
- 📝 [TabNews](https://www.tabnews.com.br/matheusribdev)

Quer um site, app ou robô de WhatsApp para o seu negócio? Fale comigo pelo
[site da Syntaxis Tech](https://www.syntaxistech.com.br/syntaxis/).

## Links úteis

- [Documentação do Claude Code](https://code.claude.com/docs/pt/overview)
- [O que são skills](https://platform.claude.com/docs/pt-BR/agents-and-tools/agent-skills/overview)
- [Plugins do Claude Code](https://code.claude.com/docs/pt/plugins)
- [Conectores MCP](https://modelcontextprotocol.io/docs/getting-started/intro)
- [Skills oficiais da Anthropic](https://github.com/anthropics/skills)

## Avalie e sugira

Usou alguma skill? A sua nota ajuda outras pessoas a escolher e me mostra o que melhorar.

- [⭐ Avaliar uma skill (1 a 5 estrelas)](https://github.com/{{OWNER}}/{{REPO}}/issues/new?template=avaliar-skill.yml)
- [💡 Sugerir uma skill nova](https://github.com/{{OWNER}}/{{REPO}}/issues/new?template=sugerir-skill.yml)
- [🐞 Avisar de um problema](https://github.com/{{OWNER}}/{{REPO}}/issues/new?template=problema.yml)
- [💬 Conversar nas Discussões](https://github.com/{{OWNER}}/{{REPO}}/discussions)

Gostou? Clique em **⭐ Star** no topo da página. É isso que faz o kit aparecer para mais gente no GitHub.

## Use, copie, mude

Pode copiar o kit inteiro ou só uma skill, mudar do seu jeito e republicar. Só mantenha a licença de cada pasta:
as minhas são MIT; as de terceiros seguem a licença original, que está junto. Para mandar para alguém:

```text
Kit do Claude em português, grátis: {{N_SKILLS}} skills, {{N_AGENTES}} agentes e {{N_PLUGINS}} plugins, com .zip pra instalar no claude.ai.
https://github.com/{{OWNER}}/{{REPO}}
```

## Créditos

Obrigado a quem escreveu e liberou essas skills e agentes:

{{CREDITOS}}

## Licença

O que é meu (skills marcadas como "própria", scripts e textos) está sob a licença MIT ([`LICENSE`](LICENSE)).
O que é de terceiros continua sob a licença original, indicada na tabela e no `LICENSE` de cada pasta.
