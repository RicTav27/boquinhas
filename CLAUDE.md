# Boquinhas ABC: instruções do projeto

PWA do Colégio IPE para crianças em alfabetização e para os pais: som de cada letra + boca animada (lábios, dentes, língua, ar, nariz). Baseado no chaveiro do alfabeto do 1º ano. 30 fichas na ordem do chaveiro + 4 de sons extras (C suave, G suave, S com som de Z, L com som de U), fora do jogo. Ordem inicial A a Z. Funciona offline.
Site: https://rictav27.github.io/boquinhas/ (GitHub Pages, branch `main`).

## Como responder ao dono
- Português do Brasil, direto, curto. Mostrar o que mudou e mandar o `index.html` para testar.
- Dizer o que foi testado e o que não foi.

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

## Fluxo de mudança
1. Editar `src/template.html`.
2. Subir `VERSION` (patch). **Obrigatório**: sem isso o service worker não atualiza os aparelhos.
3. Entrada nova no topo do `CHANGELOG.md`: `## X.Y.Z (AAAA-MM-DD)` + bullets curtos em português, do ponto de vista de quem usa.
4. `python3 testes/checar.py` (roda o build e testa no Chromium). Erro bloqueia o envio.
5. Mandar o `index.html` gerado ao dono.
6. **Commit e push só quando o dono disser "pode mandar".** Mensagem: resumo curto + versão, ex.: `Celular deitado e voltar do Android (v1.0.16)`.

## Não quebrar
- iPhone: desbloqueio de áudio, modo silencioso, área segura, iPhone SE deitado com o botão Som visível sem rolar.
- Android: voltar fecha a ficha ou a janela de instalar sem sair do app.
- "Reduzir movimento" ligado → todas as animações param.
- Volume nivelado (diferença < 1 dB, pico ≤ −2,6 dBFS). Mexeu em som → conferir o `TRIM`.
- Vogais sem vibrato. B, C, P, D, T, G, Q, K: estouro + vogalzinha. C, Q e K com o mesmo som.
- Jogo: não mistura letras com o mesmo som, não repete letra até passar todas, toca o som de novo depois de um erro.

## Textos do app
- Português formal, sem coloquialismo ("tem som de", não "vira som de"). Diminutivos para crianças podem (biquinho, juntinhos).
- Manter acentos que ajudam na pronúncia: Créc, Plóc, Tóc, Óh, "éca", "éfe".
- Fontes: letras grandes em Nunito, textos em Andika, cursiva em Playwrite BR, títulos em Baloo 2.

## Licença
- Código: PolyForm Noncommercial 1.0.0. Conteúdo: CC BY-NC-SA 4.0. Uso comercial proibido.
- Logo e nome do IPE fora da licença. Fonte nova só OFL, com a licença em `src/fonts/` + linha no `NOTICE.md`.
