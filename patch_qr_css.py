import re

with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# Update the QR mapping logic in generateDOM
qr_logic_old = '''        let qrOverlayLists = { 'bottom-right': '', 'bottom-left': '' };
        if (item.qrCodes && item.qrCodes.length > 0) {
            item.qrCodes.forEach(qr => {
                let qrImgSrc = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(qr.url)}`;
                let action = qr.type === 'video' ? `onclick="openVideoModal('${qr.url}')" title="Play Fullscreen Video"` : `onclick="window.open('${qr.url}', '_blank')" title="Visit Link"`;
                qrOverlayLists[qr.position] += `
                    <div class="qr-button" ${action}>
                        <img src="${qrImgSrc}" alt="QR Code">
                    </div>
                `;
            });
        }
        
        let qrOverlay = '';
        if (qrOverlayLists['bottom-left']) {
            qrOverlay += `<div class="qr-button-container qr-bottom-left">${qrOverlayLists['bottom-left']}</div>`;
        }
        if (qrOverlayLists['bottom-right']) {
            qrOverlay += `<div class="qr-button-container qr-bottom-right">${qrOverlayLists['bottom-right']}</div>`;
        }'''

qr_logic_new = '''        let qrOverlay = '';
        if (item.qrCodes && item.qrCodes.length > 0) {
            item.qrCodes.forEach(qr => {
                let qrImgSrc = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(qr.url)}`;
                let action = qr.type === 'video' ? `onclick="openVideoModal('${qr.url}')" title="Play Fullscreen Video"` : `onclick="window.open('${qr.url}', '_blank')" title="Visit Link"`;
                let positionClass = `qr-${qr.position}`;
                qrOverlay += `
                    <div class="qr-button ${positionClass}" ${action}>
                        <img src="${qrImgSrc}" alt="QR Code">
                    </div>
                `;
            });
        }'''

js_content = js_content.replace(qr_logic_old, qr_logic_new)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)
