import re

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# Replace the Grid and Scroll view generation logic
old_grid_scroll_pattern = r'    // E\. Generate Spread-based Grid.*?scrollContainer\.innerHTML = scrollHTML;'
old_grid_scroll_pattern2 = r'    // C\. Generate Spread-based Scroll View.*?gridContainer\.innerHTML = gridHTML;'

# We need to find the block handling C and E and replace it.
# Let's search from "// C. Generate Spread" to "gridContainer.innerHTML = gridHTML;"
pattern = r'    // C\. Generate Spread-based Scroll View.*?gridContainer\.innerHTML = gridHTML;'

new_spread_logic = '''    // C & E. Generate Staggered Spreads for Grid and Scroll
    // First spread has only a right page (index 0). Subsequent have two pages.
    const spreads = [];
    spreads.push({ left: null, right: { item: portfolioData[0], index: 0 } });
    for (let i = 1; i < portfolioData.length; i += 2) {
        spreads.push({
            left: { item: portfolioData[i], index: i },
            right: portfolioData[i+1] ? { item: portfolioData[i+1], index: i+1 } : null
        });
    }

    let gridHTML = '';
    let scrollHTML = '';
    let currentGridGroup = null;

    spreads.forEach(spread => {
        let groupForSpread = spread.left && spread.left.item.group ? spread.left.item.group 
                           : (spread.right && spread.right.item.group ? spread.right.item.group : null);
        
        if (groupForSpread && groupForSpread !== currentGridGroup) {
            currentGridGroup = groupForSpread;
            gridHTML += `<div class="grid-group-header"><h2>${currentGridGroup}</h2></div>`;
            scrollHTML += `<div class="scroll-group-header"><h2>${currentGridGroup}</h2></div>`;
        }

        const createMiniPage = (pageData) => {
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
        };

        const leftHTML = createMiniPage(spread.left);
        const rightHTML = createMiniPage(spread.right);
        const targetIndex = spread.left ? spread.left.index : spread.right.index;

        gridHTML += `
            <div class="grid-spread" onclick="goToProject('', ${targetIndex})">
                ${leftHTML}
                ${rightHTML}
            </div>
        `;
        
        scrollHTML += `
            <article class="scroll-spread" onclick="goToProject('', ${targetIndex})">
                ${leftHTML}
                ${rightHTML}
            </article>
        `;
    });

    gridContainer.innerHTML = gridHTML;
    scrollContainer.innerHTML = scrollHTML;'''

js_content = re.sub(pattern, new_spread_logic, js_content, flags=re.DOTALL)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)


# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# 1. Update #top-nav to nowrap
old_nav = """#top-nav {
    position: fixed;
    top: 1rem;
    left: 50%;
    transform: translateX(-50%);
    max-width: 90%;
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(10px);
    z-index: 200;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 1.5rem;
    padding: 0.8rem 2rem;
    border-radius: 30px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.05);
}"""

new_nav = """#top-nav {
    position: fixed;
    top: 1rem;
    left: 50%;
    transform: translateX(-50%);
    max-width: 90%;
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(10px);
    z-index: 200;
    display: flex;
    flex-wrap: nowrap;
    overflow-x: auto;
    white-space: nowrap;
    justify-content: flex-start;
    gap: 1.5rem;
    padding: 0.8rem 2rem;
    border-radius: 30px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.05);
}

#top-nav::-webkit-scrollbar {
    display: none;
}"""
css_content = css_content.replace(old_nav, new_nav)

# 2. Add .qr-button base CSS
old_qr = """.qr-button:hover {"""
new_qr = """.qr-button {
    position: absolute;
    width: 80px;
    height: 80px;
    z-index: 50;
    cursor: pointer;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.qr-button:hover {"""
if ".qr-button {" not in css_content:
    css_content = css_content.replace(old_qr, new_qr)

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

