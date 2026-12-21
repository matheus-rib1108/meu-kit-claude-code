---
name: claude-wrapped
description: Retrospectiva do ano no Claude Code no estilo "Spotify Wrapped". Lê o histórico local (~/.claude/projects) e gera uma página em stories com tokens, conversas, horas de IA trabalhando, skills e ferramentas favoritas, ritmo por mês e hora, e qual das 12 personalidades de "vibe coder" combina com você. Use quando pedirem "claude wrapped", "retrospectiva", "meu ano com o Claude", "quantos tokens gastei este ano".
---

# Claude Wrapped

Tudo roda no computador. Nada é enviado para fora: o script só lê os arquivos `.jsonl`
que o Claude Code já guarda em `~/.claude/projects` e escreve um HTML.

## Rodar

```bash
node <pasta-desta-skill>/scripts/wrapped.mjs
```

Opções: `--year 2025` (padrão: o ano atual), `--out <pasta>` (padrão: `~/claude-wrapped`),
`--no-open` (não abre o navegador), `--projects <pasta>` (outro histórico).

Saída: `claude-wrapped-<ano>.html` (os stories) e `claude-wrapped-<ano>.json` (os números).
Com muitos GB de histórico leva cerca de 1 minuto.

## Depois de rodar

1. Mostre ao usuário o resumo que o script imprime (tokens, conversas, horas, personalidade).
2. Abra o HTML. Toque ou seta → avança, ← volta. A 2ª tela é um quiz: o usuário chuta quantos tokens gastou.
3. A última tela é um cartão-resumo para tirar print e compartilhar.

## Como os números são contados

- **Tokens:** entrada + saída + cache (escrita e leitura), cada resposta contada uma vez.
- **Conversas e mensagens:** só mensagens digitadas por você (sem resultados de ferramentas nem subagentes).
- **Horas de IA:** soma do tempo ativo em cada conversa; pausas de mais de 5 minutos não contam.
- **Skills:** cada vez que uma skill foi carregada (inclusive dentro de subagentes).
- **Personalidade:** 12 perfis (Coruja da Madrugada, Maestro de Agentes, Colecionador de Skills,
  Maratonista, Metralhadora de Prompts, Arquiteto Paciente, Explorador Multiprojeto,
  Operário Constante, Guerreiro de Fim de Semana, Pesquisador Insaciável, Mestre do Terminal,
  Visionário de Produto). Cada um ganha uma nota a partir dos números; vence a maior.

## Privacidade

O HTML tem nomes de projetos e títulos de conversas. Antes de publicar ou mandar o arquivo,
avise o usuário. Para compartilhar, prefira o print da última tela.
