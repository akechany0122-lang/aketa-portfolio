import re
import os

folder = '/Users/yuyaaketa/.gemini/antigravity/scratch/PORTFOLIO'

# 1. Cleanup index.html
html_path = os.path.join(folder, 'index.html')
with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()

# Remove door overlay block
html = re.sub(r'\s*<!-- Door Entry Overlay -->.*?</div>\s*</div>\s*</div>', '', html, flags=re.DOTALL)
# One more try if the structure slightly differs
html = re.sub(r'\s*<div id="door-overlay">.*?</div>\s*</div>\s*</div>', '', html, flags=re.DOTALL)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)

# 2. Cleanup style.css
css_path = os.path.join(folder, 'style.css')
with open(css_path, 'r', encoding='utf-8') as f:
    css = f.read()

# Remove Refined Door styles
css = re.sub(r'/\* -------------- Refined Door Entry Overlay \(Final\) -------------- \*/.*', '', css, flags=re.DOTALL)

with open(css_path, 'w', encoding='utf-8') as f:
    f.write(css)

# 3. Cleanup main.js
js_path = os.path.join(folder, 'main.js')
with open(js_path, 'r', encoding='utf-8') as f:
    js = f.read()

# Remove openDoor function
js = re.sub(r'function openDoor\(\) \{.*?\}', '', js, flags=re.DOTALL)

# Remove door-reappear logic in flipBackToStart
js = js.replace("""// Show door again when reset to start
        const door = document.getElementById('door-overlay');
        if (door) {
            door.classList.remove('door-open', 'door-animating');
        }""", "")

with open(js_path, 'w', encoding='utf-8') as f:
    f.write(js)

