---
name: ponte-ias
description: Pergunta a mesma coisa para várias IAs (Codex/ChatGPT, modelos grátis do OpenCode como DeepSeek, Nemotron, Mimo, e Gemini quando logado) e junta as respostas, comparando e escolhendo a melhor. Use quando o Matheus pedir "pergunta pras outras IAs", "segunda opinião", "compara com o GPT/DeepSeek/Gemini", "faz as IAs conversarem", ou quando uma decisão importante merecer mais de uma opinião.
---

# Ponte entre IAs

Instalados no PC (15/12/2026):
- **Codex** (`codex exec`, conta ChatGPT do Matheus) — ver skill `pedir-ao-codex`.
- **OpenCode** (`opencode run`, v1.19+) — modelos grátis sem chave: `opencode/deepseek-v4.1-flash-free`, `opencode/nemotron-3.5-super-vl-free`, `opencode/mimo-v2.6-flash-free`, `opencode/hy4-flash-free` (lista: `opencode models | Select-String free`). Testados 17/12 e respondendo: flint-v1.1-free, hy4-flash-free, iceman-free, mimo-v2.6-flash-free, muse-ember-1.1-free, nemotron-3.5-lightning-free, subq-savant-1.4-free (tidepool-alpha-free não respondeu).
- **Gemini e Antigravity**: usar pelos **apps instalados no PC**, que já estão logados (Matheus, 25/12): computer-use, request_access com "Gemini" ou "Antigravity" (tier full), escrever no app e ler a resposta. O Gemini CLI (`gemini`) **não funciona mais para conta pessoal**: o login foi feito em 25/12, mas a resposta é "This client is no longer supported for Gemini Code Assist for individuals… migrate to Antigravity". Não usar.
- **Grok**: sem CLI; só pela API paga da xAI. Não usar até ele pedir.

## Como chamar (PowerShell, rodar fora da pasta do projeto)

```powershell
$t = "PERGUNTA COMPLETA AQUI"
$d = "$env:TEMP\claude\ponte"; New-Item -ItemType Directory -Force $d | Out-Null
Set-Location $d
codex exec --skip-git-repo-check -s read-only -o "$d\codex.txt" $t 2>$null | Out-Null
opencode run -m opencode/deepseek-v4.1-flash-free $t 2>$null | Out-File "$d\deepseek.txt" -Encoding utf8
opencode run -m opencode/nemotron-3.5-super-vl-free $t 2>$null | Out-File "$d\nemotron.txt" -Encoding utf8
# gemini -p $t --skip-trust 2>$null | Out-File "$d\gemini.txt" -Encoding utf8   # depois do login
```
Tarefas longas: rodar em segundo plano.

## "Fazer as IAs conversarem"
1. Rodada 1: mesma pergunta para todas.
2. Rodada 2: mandar para cada uma as respostas das outras e pedir "critique e melhore".
3. Eu (Claude) junto: o que todas concordam, onde discordam, e a minha resposta final com o porquê.

## Regras
- Pergunta completa e autocontida (elas não veem a conversa).
- Nunca mandar senha, chave, CPF, dados de cliente ou de paciente. Modelos grátis podem guardar o que recebem.
- Só leitura: não deixar outra IA editar arquivos (Codex só com `-s workspace-write` na pasta que o Matheus indicar).
- Conferir antes de repassar e dizer de qual IA veio cada coisa.
