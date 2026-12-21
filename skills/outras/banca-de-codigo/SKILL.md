---
name: banca-de-codigo
description: Banca de 5 revisores em paralelo (segurança, código, UX, QA e acessibilidade) que avaliam um site ou app e dão um veredito único "pode publicar / corrigir antes". Use quando o usuário pedir "banca", "revisão completa", "passa pela banca", ou antes de entregar um site/app a um cliente, depois de pronto e antes do site-fortress.
---

# Banca de código

Ideia tirada dos salvos do Instagram (ideia 33): em vez de uma revisão só, 5 especialistas olham o mesmo trabalho e um juiz decide.

## Como rodar

1. Defina o alvo: pasta do projeto e, se houver, a URL local ou de prévia.
2. Dispare **em paralelo, numa mensagem só**, 5 agentes com o mesmo alvo e esta instrução: "Revise só a sua área. Liste no máximo 8 achados, cada um com arquivo:linha, gravidade (crítica/alta/média/baixa) e a correção em uma linha. Não edite nada."
   - `security-auditor` — chaves expostas, entradas sem validação, cabeçalhos, dados pessoais.
   - `code-reviewer` — bugs, código morto, erros de lógica.
   - `ux-researcher` — o cliente entende em 5 s o que é e o que fazer? botões mortos, textos vazios.
   - `qa-expert` — celular 375 px e desktop, links, formulários, imagens quebradas, console.
   - `accessibility-tester` — contraste, foco no teclado, textos alternativos, `prefers-reduced-motion`.
3. Juiz (você): junte os achados, descarte repetidos e falsos positivos (confira no código), e dê o veredito:
   - **Pode publicar**: nenhum achado crítico ou alto.
   - **Corrigir antes**: liste os críticos/altos em ordem, com a correção.
4. Corrija, rode de novo só os revisores que tinham achados, e depois siga para `site-fortress` e `checklist-entrega-site`.

## Saída (em português, curta)

Veredito em 1 linha, tabela `área | achado | gravidade | correção`, e o que ficou para depois.
