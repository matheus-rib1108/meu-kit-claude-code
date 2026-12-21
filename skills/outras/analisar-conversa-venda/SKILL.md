---
name: analisar-conversa-venda
description: Dá nota por etapa a uma conversa de venda (WhatsApp colado, print, áudio transcrito ou call) e mostra exatamente onde a venda foi perdida e o que dizer na próxima mensagem. Use quando o Matheus colar uma conversa com cliente, pedir "onde eu errei", "por que não fechou", "analisa essa conversa", ou quando um lead parar de responder.
---

# Analisar conversa de venda

Entrada: a conversa (texto colado, print, transcrição). Se for print, ler a imagem. Se for áudio, transcrever antes (skill `transcribe`).

## Etapas e nota (0 a 10 cada)
1. **Abertura** — falou com a pessoa certa (dono/dona), pelo nome, sem cara de robô, com motivo claro? Prévia/benefício na 1ª mensagem?
2. **Descoberta** — fez pergunta sobre o negócio dela (de onde vêm os clientes, o que mais toma tempo, agenda, Instagram)? Ou só empurrou o produto?
3. **Valor** — mostrou o resultado pro negócio dela (mais agendamento, menos tempo no WhatsApp, aparecer no Google) com a prévia pronta, em vez de listar recursos?
4. **Objeção** — quando veio "tá caro", "vou pensar", "falar com sócio", "não é o momento", "já tenho": respondeu com pergunta (ver `ia/aulas/aula-01-objecoes.md`) ou recuou/explicou demais?
5. **Proposta** — preço claro (padrão: site R$ 700 + R$ 99/mês; barbearia R$ 98,90/mês; ver `ia/guia-vendas.md`), sem desconto antes de pedir, próximo passo definido?
6. **Fechamento** — pediu o sim / marcou dia e horário (perguntando o melhor pra pessoa)?
7. **Follow-up** — se parou de responder, lembrete no tempo certo (3 e 5 dias), mudando a abordagem?

## Saída (português, curto)
- **Nota geral** (média) e a tabela das 7 etapas com nota + 1 frase de motivo, citando a mensagem exata (com horário) quando der.
- **Onde perdeu a venda:** a mensagem/momento exato e por quê.
- **Temperatura do lead:** 0–100 (curioso × comprador) com 1 linha de justificativa.
- **Próxima mensagem pronta** pra mandar agora, no tom do Matheus (descontraído, "você", pelo nome, nunca "senhor"; link no fim). Não enviar nada: só entregar o texto.
- **Uma lição** pra levar pras próximas conversas.

## Regras
- Não inventar o que não está na conversa. Se faltar parte, dizer.
- Não citar os pais do Matheus nem "Syntaxis" se a conversa não usou.
- Dados de cliente ficam só aqui; não salvar em arquivo público.
