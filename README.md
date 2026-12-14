# Currículo da Escola do Imigrante (Uptalk)

Site do currículo: método, faixas, módulos, as 192 aulas-missão e o calendário do ano.

No ar em https://gabrielsiilvap.github.io/uptalk-curriculo/

## Como atualizar

Edite os dados e rode `python3 _src/build_site.py`, que gera o site na raiz do repositório.

- Aulas: `_src/f1.py` a `_src/f4.py` (uma faixa por arquivo, 6 módulos de 7 missões e 1 checkpoint)
- Calendário do ano: `_src/ano.py`
- Página inicial: `_src/v2.py`; moldura e páginas internas: `_src/build.py`
- Visual: `_src/premium/v3.css` (por cima de `v2.css`, `chrome.css`, `content.css`)
- Ilustrações: `assets/ill/` (geradas no Higgsfield)
- Apresentação: `_src/build_deck.py` gera `_src/deck_base.html` a partir de `_src/deck/`

O conteúdo das missões ainda é rascunho para validação pedagógica.
