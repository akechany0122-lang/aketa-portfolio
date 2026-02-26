import re

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# Merge Title pages
old_title_data = '''    {"group": "Title", "title": "Title Image 1", "subtitle": "", "image": "pages/title/title1.png", "desc": ""},
    {"group": "Title", "title": "Title Image 2", "subtitle": "", "image": "pages/title/title2.png", "desc": ""},
    {"group": "Title", "title": "Title Image 3", "subtitle": "", "image": "pages/title/title3.png", "desc": ""},'''
new_title_data = '''    {"group": "Title", "title": "Title", "subtitle": "", "image": "pages/title/title1.png", "desc": ""},'''

if old_title_data in js_content:
    js_content = js_content.replace(old_title_data, new_title_data)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)


# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# 1. Resize and restyle QR buttons
qr_pattern = r'\.qr-button \{.*?\n\}'
old_qr = """.qr-button {
    position: absolute;
    width: 80px;
    height: 80px;
    z-index: 50;
    cursor: pointer;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}"""

# A more "previous looking" UI: white background, padding, rounded, shadow.
# 以前の大きさ (probably around 50px to 60px)
new_qr = """.qr-button {
    position: absolute;
    width: 50px;
    height: 50px;
    z-index: 50;
    cursor: pointer;
    background: #fff;
    padding: 6px;
    border-radius: 8px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}"""
if old_qr in css_content:
    css_content = css_content.replace(old_qr, new_qr)


# 2. Fix Spread Gap and Decrease Spread Size
old_scroll_container = """#scroll-container {
    max-width: 800px; /* Reduced from 1200px to make spreads compact */
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 2rem;
}"""
new_scroll_container = """#scroll-container {
    max-width: 550px; /* Reduced further to make spreads more compact and add side margins */
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 2rem;
}"""
css_content = css_content.replace(old_scroll_container, new_scroll_container)

# Change grid-container to also be more constrained if needed
old_grid_container = """#grid-container {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); /* More columns, smaller items */
    gap: 2.5rem;
    padding-bottom: 5rem;
}"""
new_grid_container = """#grid-container {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); /* Smaller columns to allow more side margins */
    max-width: 1000px;
    margin: 0 auto;
    gap: 2rem;
    padding-bottom: 5rem;
}"""
css_content = css_content.replace(old_grid_container, new_grid_container)


old_grid_spread = """.grid-spread {
    display: flex;
    aspect-ratio: 1.414 / 0.5; /* Spread aspect ratio */
    cursor: pointer;
    transition: transform 0.2s ease;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    background: #fff;
    padding: 2px;
}"""
new_grid_spread = """.grid-spread {
    display: flex;
    aspect-ratio: 1.414 / 0.5;
    cursor: pointer;
    transition: transform 0.2s ease;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    background: #fff;
    padding: 0; /* Remove padding to eliminate gap around pages */
}"""
css_content = css_content.replace(old_grid_spread, new_grid_spread)

old_scroll_spread = """.scroll-spread {
    display: flex;
    aspect-ratio: 1.414 / 0.5; /* Spread aspect ratio */
    cursor: pointer;
    transition: transform 0.2s ease;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    background: #fff;
    padding: 2px;
    width: 100%; /* Take full width of scroll container */
}"""
new_scroll_spread = """.scroll-spread {
    display: flex;
    aspect-ratio: 1.414 / 0.5;
    cursor: pointer;
    transition: transform 0.2s ease;
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    background: #fff;
    padding: 0; /* Remove padding */
    width: 100%;
}"""
css_content = css_content.replace(old_scroll_spread, new_scroll_spread)

old_mini_page = """.mini-page {
    flex: 1;
    overflow: hidden;
    background: #fdfdfd;
    border: 1px solid #eee;
    position: relative; /* CRITICAL FOR QR OVERLAYS in Grid/Scroll */
}"""
new_mini_page = """.mini-page {
    flex: 1;
    overflow: hidden;
    background: #fdfdfd;
    border: none; /* Removed border to eliminate gap between pages */
    position: relative;
}"""
css_content = css_content.replace(old_mini_page, new_mini_page)


with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

