import re
import json

with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Update generateDOM logic for Spread-based Grid and Consolidated Movie View
old_loop_logic = re.search(r'portfolioData\.forEach\(\(item, index\) => \{.*?\}\);', js_content, re.DOTALL).group(0)

# We need a new logic that:
# - Generates Flip HTML (Individual pages)
# - Generates Scroll HTML (Single pages, compact)
# - Calculates Spreads for Grid View
# - Aggregates Videos for Movie View

new_generate_dom = '''    // 1. Start from blank
    let flipHTML = '';
    let navHTML = '';
    const groupStartPages = {};
    const movieGroups = {};

    // --- Process all items for different views ---
    portfolioData.forEach((item, index) => {
        // A. Flip Mode Pages
        const sideClass = index % 2 === 0 ? 'page-right' : 'page-left';
        let qrOverlay = '';
        if (item.qrCodes && item.qrCodes.length > 0) {
            item.qrCodes.forEach(qr => {
                let qrImgSrc = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(qr.url)}`;
                let action = qr.type === 'video' ? `onclick="openVideoModal('${qr.url}')"` : `onclick="window.open('${qr.url}', '_blank')"`;
                qrOverlay += `<div class="qr-button qr-${qr.position}" ${action}><img src="${qrImgSrc}"></div>`;
            });
        }
        flipHTML += `<div class="page ${sideClass}"><div class="page-content"><img src="${item.image}" class="page-image-full" loading="lazy">${qrOverlay}</div></div>`;

        // B. Top Nav Gathering
        if (item.group && !groupStartPages[item.group]) {
            groupStartPages[item.group] = index;
            navHTML += `<button class="nav-link" onclick="goToProject('${item.group}', ${index})">${item.group}</button>`;
        }

        // C. Scroll Mode (Compact Vertical)
        if (item.group && item.group !== (portfolioData[index-1] ? portfolioData[index-1].group : null)) {
            scrollContainer.insertAdjacentHTML('beforeend', `<div class="scroll-group-header"><h2>${item.group}</h2></div>`);
        }
        const scrollHTML = `
            <article class="scroll-item compact">
                <div class="scroll-image-container"><img src="${item.image}" loading="lazy">${qrOverlay}</div>
            </article>
        `;
        scrollContainer.insertAdjacentHTML('beforeend', scrollHTML);

        // D. Aggregating Movie Data
        if (item.qrCodes || item.type === "video") {
            if (!movieGroups[item.group]) movieGroups[item.group] = [];
            if (item.qrCodes) {
                item.qrCodes.forEach(q => movieGroups[item.group].push({ ...q, title: item.title }));
            } else if (item.type === "video") {
                movieGroups[item.group].push({ url: item.videoUrl, type: "video", title: item.title });
            }
        }
    });

    // E. Generate Spread-based Grid (2 pages per tile)
    let gridHTML = '';
    let currentGridGroup = null;
    for (let i = 0; i < portfolioData.length; i += 2) {
        const item1 = portfolioData[i];
        const item2 = portfolioData[i+1];
        
        if (item1.group !== currentGridGroup) {
            currentGridGroup = item1.group;
            gridHTML += `<div class="grid-group-header"><h2>${currentGridGroup}</h2></div>`;
        }
        
        gridHTML += `
            <div class="grid-spread" onclick="goToProject('', ${i})">
                <div class="mini-page"><img src="${item1.image}"></div>
                <div class="mini-page">${item2 ? `<img src="${item2.image}">` : ''}</div>
            </div>
        `;
    }
    gridContainer.innerHTML = gridHTML;

    // F. Generate Consolidated Movie View
    let finalMovieHTML = '';
    for (const [group, items] of Object.entries(movieGroups)) {
        finalMovieHTML += `
            <div class="movie-group">
                <h3>${group}</h3>
                <div class="movie-grid">
                    ${items.map(m => {
                        let icon = m.type === 'video' ? 'fa-play' : 'fa-link';
                        let action = m.type === 'video' ? `openVideoModal('${m.url}')` : `window.open('${m.url}', '_blank')`;
                        let qrImgStr = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(m.url)}`;
                        return `
                            <div class="movie-card" onclick="${action}">
                                <img src="${qrImgStr}" class="movie-qr">
                                <div class="movie-info">
                                    <div class="movie-card-title"><i class="fa-solid ${icon}"></i> ${m.title}</div>
                                </div>
                            </div>
                        `;
                    }).join('')}
                </div>
            </div>
        `;
    }
    movieContainer.innerHTML = finalMovieHTML;

    // G. Finalize
    flipBook.innerHTML = flipHTML;
    const topNav = document.getElementById('top-nav');
    if (topNav) topNav.innerHTML = navHTML;
'''

# Replace the bulky old generation logic
js_content = js_content.replace(old_loop_logic, new_generate_dom)

# Clean up redundant insertions if any
js_content = js_content.replace("const finalSide = (portfolioData.length + 1) % 2 !== 0 ? 'page-left' : 'page-right';", "// Back cover handled")
js_content = re.sub(r'flipHTML \+= `.*?`;', '', js_content, flags=re.DOTALL, count=1) # Remove the old back cover append

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)
