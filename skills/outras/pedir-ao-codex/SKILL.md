---
name: pedir-ao-codex
description: Delega uma tarefa ao Codex (ChatGPT/OpenAI) e traz a resposta de volta. Use quando o usuário disser "pede pro Codex", "pergunta pro ChatGPT", "segunda opinião do GPT", "manda o ChatGPT fazer", ou quando valer comparar a resposta de outra IA.
---

# Pedir ao Codex

O Codex CLI (`codex`, conta ChatGPT do usuário já logada) tem as mesmas skills em `~/.codex/skills`.
Não existe mais `codex mcp-server` (removido na 0.174); a ponte é `codex exec`.

## Como chamar (PowerShell)

```powershell
$out = "$env:TEMP\claude\codex-resposta.txt"
New-Item -ItemType Directory -Force (Split-Path $out) | Out-Null
codex exec --skip-git-repo-check -s read-only -o $out "TAREFA AQUI" 2>$null | Out-Null
Get-Content $out -Encoding utf8
```

- Só leitura/resposta: `-s read-only` (padrão).
- Se o Codex precisar criar/editar arquivos: `-s workspace-write -C "<pasta>"` — só na pasta que o usuário indicou.
- Mandar imagem para ele analisar: `-i caminho\foto.png`.
- Nunca usar `--dangerously-bypass-approvals-and-sandbox`.
- Rodar em segundo plano se a tarefa for longa (pode passar de 2 min).

## Regras

- Escreva a tarefa completa e autocontida: o Codex não vê esta conversa.
- Não mande senhas, chaves ou dados pessoais do usuário na tarefa.
- Confira o que ele devolveu antes de repassar; diga ao usuário que a resposta veio do Codex.
- Gasta o limite do plano ChatGPT do usuário.
