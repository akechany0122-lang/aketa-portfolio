import re

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Update portfolioData: Add a blank before the reset to push it to the right side
# Current state:
# { "group": "Kimono", "title": "Kimono Image 6", "subtitle": "", "image": "pages/kimono/6.png", "desc": "" },
# { "group": "End", "title": "Reset", "image": "pages/title/title1.png", "isExtra": true, "isReset": true }

target_reset = '{ "group": "End", "title": "Reset", "image": "pages/title/title1.png", "isExtra": true, "isReset": true }'
new_final_items = '{ "group": "End", "title": "Blank", "image": "pages/title/title1.png", "isExtra": true, "isBlank": true },\n    ' + target_reset

if target_reset in js_content and '{ "group": "End", "title": "Blank"' not in js_content:
    js_content = js_content.replace(target_reset, new_final_items)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

