import re

with open('style.css', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove the old pattern
pattern = r'/\* -------------- Door Entry Overlay -------------- \*/.*?/\* -------------- Refined Door Entry Overlay \(Final\) -------------- \*/'
new_content = re.sub(pattern, '/* -------------- Refined Door Entry Overlay (Final) -------------- */', content, flags=re.DOTALL)

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(new_content)
