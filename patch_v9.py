import re

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Add final pages to portfolioData
# Append three items to the portfolioData array:
# - One blank to finish the previous spread if needed (or just padding)
# - A full blank spread (2 pages)
# - The final right page with the logo

# First, find the end of portfolioData array
final_data_item = '{ "group": "Kimono", "title": "Kimono Image 6", "subtitle": "", "image": "pages/kimono/6.png", "desc": "" }'
new_data_items = """,
    { "group": "End", "title": "Blank", "image": "pages/title/title1.png", "isExtra": true, "isBlank": true },
    { "group": "End", "title": "Blank", "image": "pages/title/title1.png", "isExtra": true, "isBlank": true },
    { "group": "End", "title": "Reset", "image": "pages/title/title1.png", "isExtra": true, "isReset": true }"""

if final_data_item in js_content:
    js_content = js_content.replace(final_data_item, final_data_item + new_data_items)

# 2. Update generateDOM to handle the reset page and blank pages
# Specifically the createMiniPage function inside generateDOM
old_mini_page_fn = '''        const createMiniPage = (pageData) => {
            if (!pageData) return '<div class="mini-page empty-page" style="background: transparent; border: none;"></div>';
            const item = pageData.item;
            let qrOverlay = '';
            if (item.qrCodes && item.qrCodes.length > 0) {
                item.qrCodes.forEach(qr => {
                    let qrImgSrc = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(qr.url)}`;
                    let action = qr.type === 'video' ? `onclick="openVideoModal('${qr.url}')"` : `onclick="window.open('${qr.url}', '_blank')"`;
                    qrOverlay += `<div class="qr-button qr-${qr.position}" ${action}><img src="${qrImgSrc}"></div>`;
                });
            }
            return `<div class="mini-page"><img src="${item.image}" loading="lazy">${qrOverlay}</div>`;
        };'''

new_mini_page_fn = '''        const createMiniPage = (pageData) => {
            if (!pageData) return '<div class="mini-page empty-page" style="background: transparent; border: none;"></div>';
            const item = pageData.item;
            
            if (item.isBlank) {
                return `<div class="mini-page blank-page" style="background: #fff; border: none;"></div>`;
            }
            
            if (item.isReset) {
                return `
                    <div class="mini-page reset-page" onclick="if(pageFlip) pageFlip.turnToPage(0); event.stopPropagation();" style="background: #fff; display: flex; align-items: center; justify-content: center; cursor: pointer;">
                        <img src="logo/title.png" class="last-page-logo" style="width: 60%; height: auto; object-fit: contain;">
                    </div>`;
            }

            let qrOverlay = '';
            if (item.qrCodes && item.qrCodes.length > 0) {
                item.qrCodes.forEach(qr => {
                    let qrImgSrc = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(qr.url)}`;
                    let action = qr.type === 'video' ? `onclick="openVideoModal('${qr.url}')"` : `onclick="window.open('${qr.url}', '_blank')"`;
                    qrOverlay += `<div class="qr-button qr-${qr.position}" ${action}><img src="${qrImgSrc}"></div>`;
                });
            }
            return `<div class="mini-page"><img src="${item.image}" loading="lazy">${qrOverlay}</div>`;
        };'''

js_content = js_content.replace(old_mini_page_fn, new_mini_page_fn)

# Also update the flipHTML generation to handle extra pages
old_flip_loop = '''        flipHTML += `
            <div class="page ${sideClass}">
                <div class="page-content" style="position: relative;">
                    <img src="${item.image}" class="page-image-full" loading="lazy">
                    ${qrOverlay}
                </div>
            </div>`;'''

new_flip_loop = '''        if (item.isBlank) {
            flipHTML += `
                <div class="page ${sideClass}">
                    <div class="page-content" style="background: #fff;"></div>
                </div>`;
        } else if (item.isReset) {
            flipHTML += `
                <div class="page ${sideClass}">
                    <div class="page-content" style="background: #fff; display: flex; align-items: center; justify-content: center; cursor: pointer;" onclick="if(pageFlip) pageFlip.turnToPage(0);">
                        <img src="logo/title.png" style="width: 50%; height: auto; object-fit: contain;">
                    </div>
                </div>`;
        } else {
            flipHTML += `
                <div class="page ${sideClass}">
                    <div class="page-content" style="position: relative;">
                        <img src="${item.image}" class="page-image-full" loading="lazy">
                        ${qrOverlay}
                    </div>
                </div>`;
        }'''

js_content = js_content.replace(old_flip_loop, new_flip_loop)

# Hide Reset/End groups from Grid/Scroll headers
js_content = js_content.replace(
    'else if (currentGridGroup === "Title") {',
    'else if (currentGridGroup === "Title" || currentGridGroup === "End") {'
)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)


# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# 1. Update Movie Mode Spacing
old_movie_container = """/* -------------- Movie View (Updated with Thumbnails) -------------- */
.movie-grid {"""

new_movie_container = """/* -------------- Movie View (Updated with Thumbnails) -------------- */
#movie-container {
    padding: 10rem 10vw; /* Increased spacing */
    background: #fafafa;
}

.movie-grid {"""

css_content = css_content.replace(old_movie_container, new_movie_container)

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

