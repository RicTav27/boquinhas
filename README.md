# Boquinhas ABC

**Colégio IPE**

<img src="assets/logo-horizontal.svg" alt="Boquinhas ABC" width="420">

App para quem está aprendendo a ler e para os pais: **ouça o som de cada letra e veja como a boca se mexe**.
Baseado no chaveiro do alfabeto do 1º ano. Funciona no celular, no tablet e no computador, e pode ser instalado como app (PWA).

**Abrir o app:** https://rictav27.github.io/boquinhas/

## O que tem
- As 30 fichas do chaveiro, na mesma ordem, com letra de forma e cursiva, mais 4 fichas de sons extras (C suave, G suave, S com som de Z e L com som de U)
- Boca animada (lábios, dentes, língua, ar e nariz) para cada som
- Botões: Som, Barulhinho, Nome, Sílabas e palavras de exemplo
- Dica para os pais em cada letra, modo Devagar e Espelho (câmera frontal)
- Jogo: ouvir o som e escolher a letra
- Funciona sem internet depois da primeira abertura

## Instalar no celular
- **iPhone/iPad:** Safari → Compartilhar → Adicionar à Tela de Início
- **Android:** Chrome → ⋮ → Instalar app

## Mexer no app
Tudo é gerado a partir de `src/`. Depois de editar `src/template.html`:

```bash
echo "1.0.1" > VERSION      # mude a versão para os aparelhos atualizarem
python3 src/build.py        # gera index.html, 404.html, manifest.webmanifest e sw.js
```

Depois é só dar commit e push na `main`. O GitHub Pages publica sozinho.

| Pasta/arquivo | Para que serve |
|---|---|
| `index.html`, `404.html`, `sw.js`, `manifest.webmanifest` | **Gerados**, não edite à mão |
| `src/template.html` | Código do app (edite aqui) |
| `src/fonts/` | Fontes embutidas no app (Andika, Baloo 2, Playwrite BR), todas com licença livre |
| `assets/` | Logo em SVG (ícone e marca horizontal) |
| `icon-*.png`, `apple-touch-icon.png`, `favicon.*`, `og-image.png` | Ícones e imagem de compartilhamento |

## Observações
- Os sons das letras são gerados no próprio aparelho. Barulhinhos, sílabas e palavras usam a voz em português do celular.
- No iPhone, tire do modo silencioso. Na aba **Pais** há o botão **Testar som deste aparelho**.

## Licença
**CC BY-NC-SA 4.0**, © 2026 RicTav27. Uso livre e gratuito, **sem fins comerciais**.

Pode usar, copiar, adaptar e compartilhar, desde que:
- **Não venda nem lucre com isso.** Nada de app pago, curso pago, anúncios ou revenda
- **Dê o crédito**: cite o autor e o link deste projeto
- **Mantenha a mesma licença** em tudo que for criado a partir daqui

Resumo oficial em português: https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br

A logo e o nome do IPE e as fontes têm regras próprias. Veja [NOTICE.md](NOTICE.md).
