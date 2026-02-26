import re

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Prepend title logo to navHTML in generateDOM
# Find where navHTML is initialized and update it
js_content = js_content.replace(
    "let navHTML = '';",
    "let navHTML = '<img src=\"logo/title.png\" class=\"nav-title-logo\" alt=\"Title Logo\">';"
)

# 2. Update switchView to control #top-nav visibility
old_switch_view = """function switchView(targetView) {
    // Hide all
    Object.values(views).forEach(v => v.classList.remove('active'));
    Object.values(btns).forEach(b => {
        if (b.id !== 'btn-fullscreen') b.classList.remove('active');
    });

    // Show target
    views[targetView].classList.add('active');
    btns[targetView].classList.add('active');
}"""

new_switch_view = """function switchView(targetView) {
    // Hide all
    Object.values(views).forEach(v => v.classList.remove('active'));
    Object.values(btns).forEach(b => {
        if (b.id !== 'btn-fullscreen') b.classList.remove('active');
    });

    // Show target
    views[targetView].classList.add('active');
    btns[targetView].classList.add('active');

    // Control top-nav visibility: ONLY show in 'flip' mode
    const topNav = document.getElementById('top-nav');
    if (topNav) {
        if (targetView === 'flip') {
            topNav.style.display = 'flex';
        } else {
            topNav.style.display = 'none';
        }
    }
}"""

if old_switch_view in js_content:
    js_content = js_content.replace(old_switch_view, new_switch_view)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)


# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# 1. Add styling for .nav-title-logo and ensure full color
nav_title_logo_css = """
.nav-title-logo {
    height: 28px;
    width: auto;
    margin-right: 1.5rem;
    object-fit: contain;
}
"""

if ".nav-title-logo {" not in css_content:
    css_content += nav_title_logo_css

# Double check that grayscale/opacity filters are removed from .nav-logo-img (just in case)
# Already handled in previous steps, but ensuring it's "Full Color"
css_content = re.sub(r'filter:\s*grayscale\(.*?\)\s*opacity\(.*?\);', '', css_content)

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

