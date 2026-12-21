# Como trabalhar neste repositório

O usuário fala português. Responda em português, direto e curto.

## Organização das conversas

Assim que o assunto ficar claro, mova a conversa para a pasta certa da barra lateral (`list_sections` → `move_sessions` com `session_ids: ["self"]`) e troque título vago com `set_session_title`. Em silêncio. Só crie pasta nova se nenhuma servir, e avise. Tarefas agendadas não entram em pastas.

## Atalhos que não são óbvios

- Link de vídeo (Instagram, TikTok, YouTube) → skill `video-link`.
- Fazer vídeo → `playbook-que-prende` primeiro, depois `video-maker`.
- Design de site → `playbook-que-prende` + `referencias-design` + `hallmark`; antes de entregar, `anti-cara-de-ia` + `impeccable`.
- Cores → `paleta-por-negocio`; fontes → `tipografia-pares`; animação → `motion-sutil`.
- "Quanto custa?" → `cost-estimator` (preço de hoje, com fonte).
- Entregar trabalho no Teams → `entregar-trabalho-teams` (só clica em Entregar depois do ok).
- Outra conversa do Claude Code → `session-radar`; conversas do claude.ai → `claude-chats`.
- Instalar skill nova → `skill-hunter`, sempre passando por `skill-inspector` antes.
- Limite usado → `npx -y ccusage@20.0.34 daily --offline` ou a barra do `claude-hud`.
- Relatório do ecossistema: `Obsidian Vault/Claude/Pesquisa ecossistema Claude.md`.

## Sites

- Nada de gradiente roxo genérico, emojis como ícones, cards iguais em grade, frases de marketing vazias, lorem ipsum. Uma direção visual concreta, textos reais do negócio.
- **Todo site, sem exceção**, passa pela skill `site-fortress` inteira (inclui `legal-compliance`) antes de publicar. Não publicar com achado crítico/alto aberto.
- Cartão: o site nunca vê nem guarda número de cartão — checkout hospedado (Stripe Checkout, Mercado Pago Checkout Pro) e confirmação só por webhook assinado.
- Antes de dizer "pronto": rodar, testar, conferir.

## Navegador

- Nunca enviar mensagem ou publicar sem o usuário confirmar texto e destinatário.
- **Chrome (Claude in Chrome): uma aba só.** Reaproveitar a aba que já existe no grupo do Claude (`tabs_context_mcp` primeiro) e navegar nela; só criar aba nova se não houver nenhuma, e fechar no fim qualquer aba extra.

## Repositório público de skills

Tudo que for skill, agente ou kit para publicar vai para **um repositório só**: `matheus-rib1108/meu-kit-claude-code` (local `~/repos/meu-kit-claude-code`). Nunca criar repositório novo. Usar a skill `kit-sync`.
