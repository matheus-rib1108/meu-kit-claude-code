---
name: pedir-ao-chatgpt
description: Ponte Claude → ChatGPT/Codex (conta Plus do Matheus). Use para gerar ou editar FOTOS e imagens (mockup de site, foto de produto, arte de Instagram, capa de vídeo, melhorar foto de cliente), pedir segunda opinião ou rascunho ao ChatGPT. Gatilhos: "pede pro ChatGPT", "gera uma imagem/foto", "melhora essa foto", "segunda opinião do GPT", ou quando um site/vídeo precisar de imagem que o Matheus não tem.
---

# Pedir ao ChatGPT (via Codex CLI)

## Atalho (use este primeiro)

`$c = "C:\Users\user\OneDrive\Área de Trabalho\ia\ponte-ias\chatgpt\chatgpt.ps1"`

- **Conversa nova**, já com o contexto do Matheus: `& $c -Pedido "..." -Novo 2>$null`
- **Continuar a mesma conversa** (o ChatGPT lembra o que já foi dito): `& $c -Pedido "..." 2>$null`
- **Imagem**: `& $c -Imagem -Pedido "descrição + nome.png" -Saida "C:\pasta" 2>$null`. O atalho devolve o caminho do arquivo.
- **Editar uma foto ou pedir análise**: acrescente `-Anexo "C:\foto.jpg"`.

Testado em 17/12: a conversa lembrou o contexto entre as mensagens; a imagem da cadeira de barbeiro saiu realista.

A volta (ChatGPT chamando o Claude) só funciona depois que o Matheus fizer login uma vez no Claude Code de terminal. O executável fica em `%APPDATA%\Claude\claude-code\<versão>\<hash>\claude.exe`.

Os comandos abaixo são o que o atalho faz por dentro.

O Codex CLI (`codex`, v0.174+) está logado na conta ChatGPT Plus do Matheus.
- Ele gera imagens com a ferramenta nativa de imagem do ChatGPT. Testado em 17/12/2026: navalha dourada, PNG de 1254 px, ficou ótima.
- Também responde texto.
- Gasta o limite do Plus (5 h e semanal, dividido com o ChatGPT). Ver em chatgpt.com > Configurações > Uso.

## 1. Gerar ou editar imagem (o principal)

```powershell
$d = "$env:TEMP\claude\ponte\img-$(Get-Date -Format yyyyMMdd-HHmmss)"
New-Item -ItemType Directory -Force $d | Out-Null; Set-Location $d
$t = @"
Use sua ferramenta nativa de gerar imagens. <DESCRIÇÃO COMPLETA: assunto, estilo (foto de produto / foto realista / ilustração), luz, fundo, enquadramento, proporção (quadrada 1:1, vertical 9:16, horizontal 16:9), sem texto na imagem salvo se eu pedir>.
Salve nesta pasta como <nome>.png. Responda só com o nome do arquivo salvo.
"@
$t | codex exec --skip-git-repo-check -s workspace-write -C $d -o "$d\resp.txt" - 2>$null | Out-Null
Get-ChildItem $d *.png
```

- Rodar em segundo plano: pode levar de 1 a 3 min.
- **Editar ou melhorar uma foto existente:** anexe com `-i "C:\caminho\foto.jpg"` e peça, por exemplo, "use a imagem anexada como base; mantenha o produto igual; troque o fundo por…". Não invente produto diferente do real.
- Várias imagens: um pedido por imagem, ou peça "salve como a1.png, a2.png, a3.png".
- **Sempre olhe a imagem (Read) antes de usar.** Se ficou com cara de IA, mão deformada ou texto errado, peça de novo com correção.
- Para sites: converta para .jpg/.webp otimizado (Pillow no python `C:/Users/user/.claude/venvs/midia/Scripts/python.exe`) e não use imagem gerada fingindo ser foto real da loja do cliente. Use como ambiente, textura ou mockup, ou diga ao Matheus.

## 2. Texto: segunda opinião, rascunho, roteiro

```powershell
$d = "$env:TEMP\claude\ponte"; New-Item -ItemType Directory -Force $d | Out-Null; Set-Location $d
$t = (Get-Content "C:\Users\user\OneDrive\Área de Trabalho\ia\ponte-ias\chatgpt\CONTEXTO-MATHEUS.md" -Raw -Encoding utf8) + "`nPEDIDO DO CLAUDE: <pedido completo>"
$t | codex exec --skip-git-repo-check -s read-only -o "$d\resp.txt" - 2>$null | Out-Null
Get-Content "$d\resp.txt" -Encoding utf8
```

- Mande o prompt pela entrada padrão (`$t | codex exec ... -`). Um prompt longo passado como argumento deu exit 2.
- Mandar imagem para ele analisar: `-i foto.png`.

## 3. Pelo site (quando precisar do ChatGPT "de verdade", com memória)

- Na aba do Chrome (grupo do Claude), abra chatgpt.com, projeto **"Trabalho Matheus (sites, vendas e vídeos)"**. Ele já tem o CONTEXTO-MATHEUS.md e as instruções.
- Já configurados: instruções personalizadas, memória ligada e memórias salvas (17/12).
- Use para o que o Codex não faz bem: conversa longa, Work (apresentação/PDF), tarefas agendadas.

## Regras

- Pedido completo e autocontido: ele não vê esta conversa.
- Nunca mandar senha, chave, CPF, cartão, telefone ou dados de cliente ou paciente. Foto de cliente só se for do próprio negócio e para o site dele.
- Só `workspace-write` na pasta temporária criada para o pedido. Nunca `--dangerously-bypass-approvals-and-sandbox`.
- Conferir o resultado antes de repassar e dizer que veio do ChatGPT.
- Contexto do Matheus para colar: `ia/ponte-ias/chatgpt/CONTEXTO-MATHEUS.md`. Pesquisa de recursos: `ia/ponte-ias/pesquisa-chatgpt-2026-12-17.md`.
