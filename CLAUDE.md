# Boquinhas ABC: instruções do projeto

PWA do Colégio IPE para crianças em alfabetização e para os pais: som de cada letra + boca animada (lábios, dentes, língua, ar, nariz). Baseado no chaveiro do alfabeto do 1º ano. 30 fichas na ordem do chaveiro + 4 de sons extras (C suave, G suave, S com som de Z, L com som de U), fora do jogo. Ordem inicial A a Z. Funciona offline.
Site: https://rictav27.github.io/boquinhas/ (GitHub Pages, branch `main`).

## Como responder ao dono
- Português do Brasil, direto, curto. Mostrar o que mudou e mandar o `index.html` para testar.
- Dizer o que foi testado e o que não foi.
- Versão de teste: publicar sempre no artefato já existente "Boquinhas ABC Colégio IPE", como versão nova. Não criar outro artefato.
- Testes só quando necessário, para mudança grande. Durante o trabalho, no máximo uma captura de tela do trecho mexido.

## Memória entre chats
- O dono apaga o chat ao terminar cada tarefa e abre um novo para cada tarefa nova. Nunca depender do histórico de chats.
- Tudo que precisa sobreviver vai para os arquivos: `CONTEXTO.md` do Project (estado atual, pendências, regras novas) + este `CLAUDE.md`, `README.md` e `CHANGELOG.md`.
- Ao terminar cada tarefa, atualizar esses arquivos antes de o dono apagar o chat.

## Pastas
| Caminho | O que é |
|---|---|
| `src/template.html` | **Único arquivo de código a editar** (HTML + CSS + JS) |
| `src/build.py` | Embute fontes, logo do IPE e áudio silencioso em base64 e gera os arquivos da raiz |
| `src/fonts/` | Fontes OFL + licenças |
| `src/ipe-logo.png`, `src/silent.b64` | Logo do IPE (fora da licença) e áudio silencioso do desbloqueio do iPhone |
| `index.html`, `404.html`, `sw.js`, `manifest.webmanifest` | **Gerados. Nunca editar à mão** |
| `assets/icons/` | Favicon, ícones do app e da Apple |
| `assets/logo/` | Logo em SVG (ícone e marca horizontal) |
| `assets/og-image.png` | Imagem de compartilhamento |
| `testes/checar.py` | Checagem antes de enviar |

Dentro do template: `REST`/`POSE` (poses da boca), `SYN` (síntese, formantes), `L` (fichas: letra, sílabas, palavras, dica), `TRIM` (nivelamento em dB), `speak`/`pickVoice` (voz pt-BR), `DECK` (jogo em baralho).
Nas fichas: `extra:1` = ficha de som extra (borda tracejada); `hl` = regex do trecho destacado nas palavras (com 2 grupos, destaca o 2º). Sons sintetizados ficam em `PLAYING`; `stopAll` corta fala e som.

## Fluxo de mudança
1. Editar `src/template.html`.
2. Subir `VERSION` (patch). **Obrigatório**: sem isso o service worker não atualiza os aparelhos.
3. Entrada nova no topo do `CHANGELOG.md`: `## X.Y.Z (AAAA-MM-DD)` + bullets curtos em português, do ponto de vista de quem usa.
4. `python3 src/build.py` (precisa imprimir `ok vX.Y.Z`). **Não rodar os testes nesta etapa.**
5. Mandar o `index.html` gerado ao dono.
6. **Commit e push só quando o dono disser "pode mandar".** Só aí testar, no tamanho da mudança (erro bloqueia o envio):
   - **Pequena** (texto, palavra, emoji, dica, documentação): `python3 testes/checar.py --rapido` (build e arquivos, sem navegador).
   - **Grande** (JS, CSS, layout, som, jogo, service worker): `python3 testes/checar.py` completo.
   - Na dúvida, completo.
   - Durante o trabalho, teste só se for preciso confirmar um bug, e só o trecho em questão.
   - Versão grande (JS, service worker, recurso novo): antes do envio, rodar de novo a auditoria de segurança da Cloudflare (github.com/cloudflare/security-audit-skill) no modo incremental, com a base guardada fora do repositório (pasta boquinhas/auditoria nos arquivos do Claude, com o passo a passo). A base não vai para o GitHub.
   - Mensagem do commit: resumo curto + versão, ex.: `Celular deitado e voltar do Android (v1.0.16)`.

## Não quebrar
- iPhone: desbloqueio de áudio, modo silencioso, área segura, iPhone SE deitado com o botão Som visível sem rolar.
- Android: voltar fecha a ficha ou a janela de instalar sem sair do app.
- "Reduzir movimento" ligado → todas as animações param.
- Volume nivelado (diferença < 1 dB, pico ≤ −2,6 dBFS). Mexeu em som → conferir o `TRIM`.
- Vogais sem vibrato. B, C, P, D, T, G, Q, K: estouro + vogalzinha. C, Q e K com o mesmo som.
- Jogo: não mistura letras com o mesmo som, não repete letra até passar todas, toca o som de novo depois de um erro.
- Trocar/fechar ficha ou mudar de aba corta o som anterior; o som automático da ficha não toca ficha antiga (testado no checar.py).
- Palavras bíblicas: poucas e só as principais (Jesus, Maria, Noé, Davi, Bíblia, céu). Escola cristã, mas sem exagero.

- Trocar de aba, fechar a ficha ou ir para segundo plano para som, boca animada e temporizadores do jogo (`stopAll(true)`, `GT`, `RP`, `AUTO`). Fala nova de acerto/erro no jogo respeita `GVOICE` (botão 🗣️, chave `bq_gvoice`).
- Aba Pais: negrito só nos títulos (h2) e no botão. Não usar `<b>` em texto novo da aba; `#v-pais b,#v-pais .warn,#v-pais summary` ficam com peso normal (cobre texto gerado por JS).
- Foco e leitor de tela: contorno `:focus-visible` só no teclado; `#dcard` recebe o foco ao abrir, sem contorno; ao fechar, o foco volta à letra só se a navegação for por teclado. `#gfb` com `aria-live`, aba ativa com `aria-current`.
- Separador de nome: " - " (hífen com espaços) entre "Boquinhas ABC", "Colégio IPE" e "1º ano", inclusive na imagem `assets/og-image.png`.

## Textos do app
- Pouco texto explicativo na tela: o dono não quer frases de ajuda para tudo. Só texto que resolve problema real (instalar, sem som). Nada de subtítulo ou dica nova sem pedido.
- Português formal, sem coloquialismo ("tem som de", não "vira som de"). Mensagens na forma impessoal ("Não foi possível…", não "Não consegui…"). Diminutivos para crianças podem (biquinho, juntinhos).
- Manter acentos que ajudam na pronúncia: Créc, Plóc, Tóc, Óh, "éca", "éfe".
- Fontes: letras grandes em Nunito, textos em Andika, cursiva em Playwrite BR, títulos em Baloo 2.

## Licença
- Código: PolyForm Noncommercial 1.0.0. Conteúdo: CC BY-NC-SA 4.0. Uso comercial proibido.
- Logo e nome do IPE fora da licença. Fonte nova só OFL, com a licença em `src/fonts/` + linha no `NOTICE.md`.
