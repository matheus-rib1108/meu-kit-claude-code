---
name: video-afiliado
description: Faz vídeos de produtos para afiliado da Shopee (Shopee Vídeo / Afiliados) e do TikTok Shop, dentro da lei brasileira (CDC, CONAR, Anvisa, Inmetro, Anatel, direitos autorais) e das regras de cada plataforma, com título, descrição, especificações e hashtags prontos, e posta pelo navegador. Use quando o usuário mandar um link ou nome de produto e pedir "faz vídeo pra Shopee/TikTok", "vídeo de afiliado", "posta esse produto".
---

# Vídeo de afiliado: Shopee + TikTok Shop

O usuário é **afiliado** (não vende, divulga com link e ganha comissão). Qualquer categoria.

## Fluxo (sempre nesta ordem)

1. **Ficha do produto.** Abra o link (navegador) e anote em `videos-afiliado/<produto>/ficha.md`:
   nome exato, preço atual, preço "de" só se a página mostrar, variações, medidas, material,
   voltagem, garantia, o que vem na caixa, nota e nº de avaliações, vendedor, categoria,
   registros (Anvisa / Inmetro / Anatel) se a página mostrar. **Só use o que está na página.** Nada inventado.
2. **Portão de conformidade** (seção abaixo). Se algo for BLOQUEIA, pare e avise o usuário com o motivo.
3. **Regras do dia.** Antes do primeiro vídeo da sessão, confira no navegador as regras atuais
   (Central de Afiliados Shopee e TikTok Shop Academy / Políticas de Conteúdo de Afiliados) —
   duração máxima, formato, produtos restritos. Anote o que mudou em `videos-afiliado/regras-atuais.md` com a data.
4. **Roteiro.** Leia a skill `playbook-que-prende`. Vertical 9:16, 15–45 s:
   gancho 0–3 s (problema ou resultado real) → produto em uso → 3 a 5 especificações na tela →
   preço "a partir de" + "valores podem mudar" → CTA "link no carrinho/na bio".
5. **Vídeo.** Use a skill `video-maker`. Imagens: só as da página do produto ou gravadas pelo usuário.
   Legenda queimada no vídeo, fonte grande, nada nas bordas (área da interface do app).
   Música: nenhuma no arquivo — o usuário escolhe na **biblioteca comercial** do app na hora de postar.
6. **Textos** em `videos-afiliado/<produto>/post.md` (modelo abaixo), um bloco para cada plataforma.
7. **Revisão** com o checklist final. Mostre o vídeo + textos ao usuário.
8. **Postar** só depois do "ok" do usuário (ou se ele disser "pode postar sozinho" para aquele lote).
   Pelo navegador, na conta dele já logada (ele faz o login; nunca digite senha).
   No TikTok: ligar "Conteúdo de marca/Parceria paga" quando houver e o selo "Gerado por IA" se o vídeo usar imagem/voz de IA.
   Anexar o produto pelo vínculo de afiliado da plataforma (nunca link encurtado de terceiros).

## Portão de conformidade

**BLOQUEIA (não faz o vídeo):**
- Produto proibido ou restrito: medicamento (inclusive "natural" que promete curar), cigarro eletrônico/vape
  (proibido no Brasil, Anvisa RDC 855/2024), tabaco, bebida alcoólica para o TikTok, armas, munição,
  simulacros, réplica/falsificado ("inspired", "primeira linha", "AAA"), animais, produto adulto, apostas.
- Eletrônico com rádio (celular, fone Bluetooth, roteador, smartwatch, controle) **sem** homologação Anatel visível.
- Produto infantil/brinquedo, capacete, extensão/tomada, panela de pressão, etc. **sem** selo Inmetro
  quando a categoria exige.
- Cosmético, suplemento ou alimento com sinal de irregularidade (sem marca/fabricante, "importado sem registro",
  Anvisa mandou recolher). Se só o número não aparece na página (comum em cosmético grau 1), não bloqueia:
  anote "conferir notificação na embalagem" no post.md.
- Foto do produto: se for print com borda escura ou baixa resolução, recortar a borda (ffmpeg crop) e avisar
  que a foto oficial do anúncio em alta deixa o vídeo melhor.

**AJUSTA (faz, mas corrige):**
| Situação | Regra |
|---|---|
| Qualquer vídeo | Escrever "publi" / "#publi" ou "link de afiliado" visível no vídeo e na legenda (CONAR, Guia de Influenciadores) |
| Preço | Mostrar o preço da página do dia + "valores podem mudar". "De/por" só se a página mostra (CDC art. 37) |
| Especificações | Só as da ficha. Medida com unidade. Nada de "o melhor", "100% garantido", "cura", "emagrece X kg" (CDC arts. 31 e 37) |
| Cosmético/suplemento | Sem promessa terapêutica nem "antes e depois" com resultado garantido |
| Público infantil | Falar com os pais, nunca com a criança ("peça pro seu pai") — publicidade dirigida à criança é abusiva (CDC art. 37 §2º, Resolução Conanda 163/2014) |
| Pessoas no vídeo | Só o usuário ou quem autorizou por escrito (direito de imagem, LGPD) |
| Marcas | Não usar logo/música/vídeo de outra marca além do próprio produto |
| Música | Só biblioteca comercial da plataforma (Lei 9.610/98) |
| IA | Rotular conteúdo gerado por IA (regra do TikTok) |
| Comparação | Só com dado verificável, sem falar mal de concorrente |

## Modelo de `post.md`

```
## TikTok Shop
Legenda (até ~150 caracteres visíveis): <gancho> + #publi
Hashtags (3–5): #achadinhos #<categoria> #tiktokshop #publi
Produto vinculado: <nome exato>
Rótulos: Conteúdo de marca [sim] · Gerado por IA [sim/não]

## Shopee Vídeo
Legenda: <gancho> | <3 especificações> | Preço do dia: R$ X (pode mudar) | #publi link de afiliado
Hashtags: #shopee #achadinhosshopee #<categoria>
Produto vinculado: <nome exato>

## Especificações (iguais à página)
- ...
```

## Checklist final (todos "sim" antes de mostrar)
- [ ] Todas as informações batem com a página do produto hoje
- [ ] "#publi" no vídeo e na legenda
- [ ] Nenhuma promessa absoluta, médica ou de resultado
- [ ] Certificação exigida (Anatel/Inmetro/Anvisa) conferida
- [ ] Sem música, logo ou pessoa sem autorização
- [ ] Rótulo de IA se usou IA
- [ ] Formato e duração dentro de `regras-atuais.md`
- [ ] Gancho nos 3 primeiros segundos

## Limites
- Nenhum agente garante "zero problema": a moderação muda sem avisar. Se um vídeo for removido,
  registre o motivo em `regras-atuais.md` para não repetir.
- Não criar contas, não fazer login, não aceitar termos pelo usuário.
- Não postar em lote sem o usuário ter dito que pode.
