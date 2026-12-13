# Changelog

## 1.0.21 (2026-12-12)
- Atualizar o Boquinhas não apaga mais a cópia offline de outros apps do mesmo site (como o MedPrumo)
- Selo "Sem voz" com texto mais escuro, mais fácil de ler
- Contorno visível em botões e abas ao navegar pelo teclado
- Leitor de tela: a ficha recebe o foco ao abrir e, no teclado, o foco volta à letra ao fechar; "Muito bem!" e "Tente de novo!" do jogo são anunciados; a aba ativa é informada

## 1.0.20 (2026-12-07)
- Aba Pais com negrito só nos títulos
- Aba Pais: aviso da voz logo abaixo do teste de som e rodapé (versão e licença) separado por uma linha
- Jogo: botão 🗣️ no canto para ligar ou desligar a fala de acerto ("Muito bem! É o..."). O som da letra continua. A escolha fica guardada
- Jogo: o cartão ocupa a tela toda, com boca e botões maiores, sem espaço sobrando embaixo
- Sons, boca animada e temporizadores do jogo param ao trocar de aba, fechar a ficha ou ir para segundo plano (antes o jogo podia tocar um som com o app em segundo plano, e um erro seguido de troca rápida de aba tocava o som duas vezes)
- Imagem de compartilhamento com "Colégio IPE - 1º ano" (hífen no lugar da vírgula)
- Limpeza do código: sobras e regras de CSS repetidas removidas, sem mudança no uso
- Em "Sem som?", o caminho do iPhone e o do Android ficam em linhas separadas

## 1.0.19 (2026-12-06)
- Prévia do link no WhatsApp: título com traço ("Boquinhas ABC - Colégio IPE"), descrição mais curta e dados da imagem completos
- "Colégio IPE - 1º ano" no topo do app, "Colégio IPE - Boquinhas ABC" na aba Pais e "Boquinhas ABC - Colégio IPE" como nome do app instalado

## 1.0.18 (2026-12-06)
- Sons das letras mais suaves: voz com menos zumbido e um pouco mais grave
- S, Z, F, V, X e J com menos chiado agudo
- Estouros de P, T, K, D e G menos secos e sem apito
- Animações pequenas: botões afundam ao toque, a ficha entra deslizando ao trocar de letra, o emoji balança e o botão Som pulsa enquanto toca, palavras e abas com entrada suave (desligam com "Reduzir movimento")
- Botão Espelho ocupa a linha toda quando ficaria sozinho; botões A a Z e Vogais e consoantes com a mesma largura
- Aba Pais com menos texto: 4 itens em "Como usar com a criança"
- Menos texto explicativo: a dica para os pais começa fechada, e o topo e o botão de instalar ficam sem frases extras

## 1.0.17 (2026-12-06)
- Passar as fichas rápido ou voltar logo não toca mais o som de uma ficha anterior
- Trocar de ficha, fechar ou mudar de aba corta o som que estava tocando, sem sons um por cima do outro
- Rolar a ficha para cima ou para baixo não troca mais de letra sem querer
- Palavras de exemplo destacam a letra que faz o som, onde ela estiver: so**l**, ca**s**a, a**r**ara, **qu**eijo
- Palavras novas: Jesus, Maria, Noé, Davi, Bíblia e céu. No Z, "azul" deu lugar a zoológico (no fim da palavra o Z tem som de S)
- B com tambor 🥁 no lugar da bomba e onomatopeias em português: Bbbum! e Dim-dom. J com ♨️ (micro-ondas esquentando)
- Sílabas do C ficam ca e co, e as do K ficam ka, ke, ki e ko
- Fichas de sons extras (C suave, G suave, S com som de Z, L com som de U) com borda tracejada, e explicação na aba Pais
- Mensagens da câmera e da voz revisadas para a forma impessoal

## 1.0.16 (2026-12-06)
- Arquivos do projeto organizados: ícones em assets/icons, logo em assets/logo. Nada muda no uso do app
- Imagem de compartilhamento passa a ficar em assets/og-image.png
- Nova checagem automática (testes/checar.py) que testa fichas, botões, jogo, celular deitado e "reduzir movimento" antes de cada envio

## 1.0.15 (2026-12-06)
- Celular deitado: ficha e boca lado a lado, com o botão Som visível sem rolar, até no iPhone SE
- Botão e gesto de voltar do Android fecham a ficha ou a janela de instalar, sem sair do app
- Rótulo A a Z na mesma fonte das letras

## 1.0.14 (2026-12-05)
- Voltaram as formas com acento que ajudam na pronúncia: botões Créc, Plóc, Tóc e Óh, dica do E com éca e explicação dos pais com éfe

## 1.0.13 (2026-12-05)
- Textos revisados para tirar expressões coloquiais: "vira som de" virou "tem som de", "fica igual ao" virou "passa a soar como", "não dá para instalar" virou "não é possível instalar", entre outros. Os diminutivos para as crianças (biquinho, juntinhos) continuam

## 1.0.12 (2026-12-05)
- Letras grandes na fonte Nunito: o a com duas voltas, igual ao do chaveiro e dos livros, e o l com perninha, que não se confunde com o I. Textos seguem em Andika, a cursiva segue em Playwrite BR
- Ortografia: botões com Crec, Ploc, Toc e Oh sem acento, dica do E com eca e explicação dos pais com efe. A voz continua pronunciando certo

## 1.0.11 (2026-12-05)
- Tirei o balanço do emoji e o pulo das letras na ficha

## 1.0.10 (2026-12-05)
- Boca revisada: E fechado e I mostram a frestinha entre os dentes (antes ficavam iguais ao S). No C, K, G e R forte a língua aparece subindo do fundo, no lugar de uma barra
- Q: dica corrigida (em que e qui o U fica mudo), sílabas que e qui sem biquinho, palavras quadro, queijo e quilo
- Animações novas e leves: letras pulam quando o som toca, emoji dá um oi ao abrir a ficha, fichas entram em cascata, estrelinhas no acerto do jogo
- Jogo: depois de um erro, o som toca de novo sozinho
- Todas as animações param se o aparelho estiver com "reduzir movimento" ligado

## 1.0.9 (2026-12-04)
- Licença: código sob PolyForm Noncommercial 1.0.0, com uso liberado em aulas, atendimentos e terapias, inclusive particulares. Textos, ícones, imagens e logo seguem em CC BY-NC-SA 4.0 (LICENSE-CONTEUDO)

## 1.0.8 (2026-12-04)
- Logo nova com símbolo no lugar da letra: balão de fala com ondas de som. Ícones, favicon, imagem de compartilhamento e marca horizontal refeitos

## 1.0.7 (2026-12-04)
- Volume dos sons nivelado: todos os sons ficam com a mesma força para o ouvido (diferença caiu de 6 dB para menos de 1 dB). Nenhum som estoura e o pico mais alto ficou em −2,6 dBFS

## 1.0.6 (2026-12-04)
- A a Z agora é a ordem inicial das letras

## 1.0.5 (2026-12-04)
- Escolha da ordem das letras na tela inicial: vogais e consoantes, ou ordem alfabética de A a Z. A escolha fica guardada e os botões de anterior e próxima seguem a ordem escolhida

## 1.0.4 (2026-12-03)
- Botão "Instalar na tela de início" na tela inicial: no Android abre o pedido do navegador, no iPhone e iPad mostra o passo a passo. Some quando o app já está instalado
- Fichas novas para letras com outro som: C suave (ce, ci = som de S), G suave (ge, gi = som de J), S entre vogais (som de Z, casa) e L no fim da sílaba (som de U, sol). Ficam fora do jogo para não confundir
- Tirei a marcação de concluído das letras
- Jogo em baralho: nenhuma letra se repete até passarem todas, as últimas respostas saem por último e as opções erradas mudam a cada rodada

## 1.0.3 (2026-12-03)
- B, C, P, D, T, G, Q e K agora fazem o som da consoante (estouro + vogalzinha) no lugar de falar uma palavra. C, Q e K têm o mesmo som
- Vogais sem tremido: tirei o vibrato da voz sintética (E, O, A, M e N oscilavam entre 8% e 21% e agora ficam abaixo de 2%)
- Jogo não mistura mais letras com o mesmo som

## 1.0.2 (2026-12-03)
- Licença CC BY-NC-SA 4.0: uso livre sem fins comerciais, proibido vender. Arquivos LICENSE e NOTICE.md, licenças das fontes e aviso no rodapé do app

## 1.0.1 (2026-12-03)
- Logo nova: balão de fala com a letra a, mais simples e amigável. Ícones, favicon, imagem de compartilhamento e marca horizontal refeitos

## 1.0.0 (2026-12-03)
- Primeira versão: 30 fichas do alfabeto com boca animada, sons gerados no aparelho, sílabas, palavras, jogo e dicas para os pais
- PWA instalável, com cópia para uso sem internet
- Logo, ícones (normal, maskable, iOS), favicon e imagem de compartilhamento
- Ajustes para iPhone, iPad e Android: desbloqueio de áudio, área segura, telas pequenas e teste de som
