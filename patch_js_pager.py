import re

with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

pager_setup = '''
    // Pagination Controls
    const btnPrev = document.getElementById('btn-prev-page');
    const btnNext = document.getElementById('btn-next-page');

    if (btnPrev && btnNext) {
        btnPrev.addEventListener('click', () => {
            if (pageFlip) pageFlip.flipPrev();
        });
        btnNext.addEventListener('click', () => {
            if (pageFlip) pageFlip.flipNext();
        });
    }'''

if 'const btnPrev' not in js_content:
    js_content = js_content.replace(
        "btns.movie.addEventListener('click', () => switchView('movie'));",
        "btns.movie.addEventListener('click', () => switchView('movie'));\n" + pager_setup
    )

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

