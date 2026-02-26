import re

with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# Fix QR Overlay missing position: relative
# In Flip Mode (A):
# Old: `<div class="page-content">`
# New: `<div class="page-content" style="position: relative;">`
js_content = js_content.replace(
    '''<div class="page-content">
                    <img src="${item.image}" class="page-image-full" loading="lazy">
                    ${qrOverlay}
                </div>''',
    '''<div class="page-content" style="position: relative;">
                    <img src="${item.image}" class="page-image-full" loading="lazy">
                    ${qrOverlay}
                </div>'''
)

# Convert Scroll View (C) to Spread-based logic using a similar approach to Grid
# Since we need pairs, we must rewrite section C. We will strip the old loop logic for C
# and add a new loop for Scroll View just like we did for Grid View (E).

# 1. Remove old section C from the forEach loop
old_c_pattern = r'        // C\. Scroll Mode.*?scrollContainer\.insertAdjacentHTML\(\'beforeend\', scrollItemHTML\);'
js_content = re.sub(old_c_pattern, '', js_content, flags=re.DOTALL)

# 2. Add an updated Scroll Mode loop right before Grid Mode (E)
new_scroll_loop = '''    // C. Generate Spread-based Scroll View
    let scrollHTML = '';
    let currentScrollGroup = null;
    for (let i = 0; i < portfolioData.length; i += 2) {
        const item1 = portfolioData[i];
        const item2 = portfolioData[i+1];
        
        if (item1.group !== currentScrollGroup) {
            currentScrollGroup = item1.group;
            scrollHTML += `<div class="scroll-group-header"><h2>${currentScrollGroup}</h2></div>`;
        }
        
        let qrOverlay1 = '';
        if (item1.qrCodes && item1.qrCodes.length > 0) {
            item1.qrCodes.forEach(qr => {
                let qrImgSrc = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(qr.url)}`;
                let action = qr.type === 'video' ? `onclick="openVideoModal('${qr.url}')"` : `onclick="window.open('${qr.url}', '_blank')"`;
                qrOverlay1 += `<div class="qr-button qr-${qr.position}" ${action}><img src="${qrImgSrc}"></div>`;
            });
        }
        
        let qrOverlay2 = '';
        if (item2 && item2.qrCodes && item2.qrCodes.length > 0) {
            item2.qrCodes.forEach(qr => {
                let qrImgSrc = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(qr.url)}`;
                let action = qr.type === 'video' ? `onclick="openVideoModal('${qr.url}')"` : `onclick="window.open('${qr.url}', '_blank')"`;
                qrOverlay2 += `<div class="qr-button qr-${qr.position}" ${action}><img src="${qrImgSrc}"></div>`;
            });
        }

        scrollHTML += `
            <article class="scroll-spread" onclick="goToProject('', ${i})">
                <div class="mini-page"><img src="${item1.image}" loading="lazy">${qrOverlay1}</div>
                <div class="mini-page">${item2 ? `<img src="${item2.image}" loading="lazy">${qrOverlay2}` : ''}</div>
            </article>
        `;
    }
    scrollContainer.innerHTML = scrollHTML;

'''
js_content = js_content.replace('    // E. Generate Spread-based Grid', new_scroll_loop + '    // E. Generate Spread-based Grid')

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

