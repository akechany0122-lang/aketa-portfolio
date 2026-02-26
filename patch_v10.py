import re

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Update portfolioData: Remove two blanks, keep one reset
old_data_items = """,
    { "group": "End", "title": "Blank", "image": "pages/title/title1.png", "isExtra": true, "isBlank": true },
    { "group": "End", "title": "Blank", "image": "pages/title/title1.png", "isExtra": true, "isBlank": true },
    { "group": "End", "title": "Reset", "image": "pages/title/title1.png", "isExtra": true, "isReset": true }"""

new_data_item = """,
    { "group": "End", "title": "Reset", "image": "pages/title/title1.png", "isExtra": true, "isReset": true }"""

if old_data_items in js_content:
    js_content = js_content.replace(old_data_items, new_data_item)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)


# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# 1. Increase gaps in Movie View
old_movie_grid_gap = "gap: 2.5rem;"
new_movie_grid_gap = "gap: 4.5rem;"

# Only replace within the Movie View section
movie_section_regex = r'(\/\* -------------- Movie View \(Updated with Thumbnails\) -------------- \*\/.*?\.movie-grid \{.*?)gap: 2\.5rem;'
css_content = re.sub(movie_section_regex, r'\1gap: 4.5rem;', css_content, flags=re.DOTALL)

# 2. Increase group gap in Movie View
old_movie_container_gap = "gap: 4rem;"
new_movie_container_gap = "gap: 8rem;"
# We need to make sure we don't accidentally replace other gaps.
# #movie-container gap was already in style.css or added in patch_v9.
# Let's check if #movie-container has a gap property.
if "#movie-container {" in css_content:
    if "gap:" in css_content.split("#movie-container {")[1].split("}")[0]:
        css_content = css_content.replace("gap: 4rem;", "gap: 8rem;")
    else:
        # Add gap if missing
        css_content = css_content.replace("#movie-container {", "#movie-container {\n    display: flex;\n    flex-direction: column;\n    gap: 8rem;")

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

