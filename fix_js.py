import re
with open('main.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Remove the broken closing part of the deleted openDoor function
js = js.replace(", 1200);\n}", "")
js = js.replace(", 1200); \n}", "")

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js)
