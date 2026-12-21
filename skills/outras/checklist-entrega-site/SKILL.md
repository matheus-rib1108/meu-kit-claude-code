---
name: checklist-entrega-site
description: Checklist único de entrega e pós-publicação de site de cliente (acabamento, SEO básico, desempenho, LGPD, Google). Use antes de mandar o link final de qualquer site/prévia ao cliente, quando o usuário disser "tá pronto?", "pode entregar", "publica", "go live", e logo depois de publicar no domínio do cliente.
---

# Checklist de entrega de site

Rode na ordem. Item que falhar: corrigir antes de entregar. Não marcar nada sem abrir e conferir de verdade.

## 1. Antes de publicar (no navegador, celular 375px e desktop)
- [ ] Sem rolagem horizontal no celular; botões com área de toque ≥ 44px.
- [ ] Botão de WhatsApp com número e mensagem certos (clicar e conferir o `href`).
- [ ] Todos os links e âncoras funcionam; logo leva ao início; 404 própria.
- [ ] Textos reais do negócio (nada de lorem ipsum, número ou depoimento inventado).
- [ ] Fotos comprimidas (WebP/AVIF, `loading="lazy"` abaixo da dobra, `width`/`height` definidos).
- [ ] Console do navegador sem erros; nenhuma requisição 404.
- [ ] `anti-cara-de-ia` (detector + revisão visual) e `impeccable` passados.

## 2. SEO e compartilhamento
- [ ] `<title>` e `<meta name="description">` por página, com o nome do negócio e a cidade.
- [ ] `og:title`, `og:description`, `og:image` (1200×630) e `twitter:card` — testar colando o link no WhatsApp.
- [ ] Favicon (ico + 180px apple-touch-icon) e `theme-color`.
- [ ] `lang="pt-BR"`, um `<h1>` por página, títulos em ordem.
- [ ] `sitemap.xml` e `robots.txt` apontando para o sitemap.
- [ ] Dados estruturados `LocalBusiness` (nome, endereço, telefone, horário) — skill `schema`.
- [ ] URL canônica no domínio final (sem duplicar com o domínio de prévia).

## 3. Desempenho e acessibilidade
- [ ] PageSpeed Insights (celular): desempenho ≥ 90, acessibilidade ≥ 95. Anotar os números.
- [ ] Contraste de texto ok, `alt` nas imagens, foco visível no teclado, `prefers-reduced-motion` respeitado.

## 4. Segurança e LGPD
- [ ] Skill `site-fortress` inteira (inclui `legal-compliance`): nenhum achado crítico/alto aberto.
- [ ] Política de privacidade e termos no rodapé; aviso de cookies só se houver cookie não essencial.
- [ ] Nenhuma chave/segredo no código público; HTTPS forçado.
- [ ] Pagamento só por checkout hospedado; confirmação por webhook assinado.

## 5. Depois de publicar (domínio do cliente)
Precisam do login Google do cliente — passar o passo a passo pra ele ou fazer junto:
- [ ] Google Search Console: adicionar o domínio, enviar o `sitemap.xml`.
- [ ] Perfil da Empresa no Google (Meu Negócio): colocar o link do site.
- [ ] Bing Webmaster Tools (importa do Search Console).
- [ ] Analytics leve sem banner (Vercel Web Analytics ou Plausible), se o cliente quiser números.
- [ ] Site nos diretórios locais e na bio do Instagram do cliente.
- [ ] Mesmo nome, endereço e telefone em outros mapas (o Google e o ChatGPT confiam mais quando acham o negócio em vários lugares): Apple Business Connect (Mapas e Siri), Bing Places, Waze e o Instagram/Facebook do negócio.

Para as IAs acharem o negócio: `llms.txt` na raiz (nome, o que faz, cidade, serviços, contato, links das páginas) e dados estruturados `LocalBusiness` com endereço e horário iguais ao Google.

Formulários (antes de publicar): campo de e-mail com `type="email"`, telefone com `type="tel"`, valor com `inputmode="numeric"` (o celular abre o teclado certo); um só botão principal por tela.

## 6. Entrega
- Abrir o link final uma última vez, conferir, e só então mandar. Link no fim da mensagem.
- Registrar no `previas/_direcoes.md` a direção visual usada (fonte, paleta, hero).
