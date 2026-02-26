import re

with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# Remove the problematic CSS block
problematic_css = """/* Hide top-nav when not in flip view */
body:not(.viewing-flip) #top-nav {
    display: none !important;
}"""
css_content = css_content.replace(problematic_css, "")

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# Add initial switchView call
# Find DOMContentLoaded end and add it
js_content = js_content.replace(
    "setupEventListeners();",
    "setupEventListeners();\n    switchView('flip');"
)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)
