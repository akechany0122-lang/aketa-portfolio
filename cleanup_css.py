import re

with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# Remove the old door overlay styles (the one BEFORE "Refined")
old_pattern = r'/\* -------------- Door Entry Overlay -------------- \*/.*?/\* -------------- Refined Door Entry Overlay -------------- \*/'
css_content = re.sub(old_pattern, '/* -------------- Refined Door Entry Overlay -------------- */', css_content, flags=re.DOTALL)

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)
