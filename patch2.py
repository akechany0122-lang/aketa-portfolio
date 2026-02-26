import re
import json

# 1. GENERATE NEW DATA
groups = ['title', 'passpeople', 'jagda', 'ieicon', 'chany', 'susi', 'home', 'natto', 'suihanki', 'ac', 'mikanten', 'palette', 'kimono']
counts = { 'title': 3, 'passpeople': 12, 'jagda': 4, 'ieicon': 8, 'chany': 10, 'susi': 10, 'home': 8, 'natto': 8, 'suihanki': 8, 'ac': 4, 'mikanten': 8, 'palette': 6, 'kimono': 6 }

qr_map = {
    'pages/passpeople/8.png': [{'url': 'pages/passpeople/movie.mp4', 'type': 'video', 'position': 'bottom-right'}],
    'pages/passpeople/12.png': [{'url': 'https://akechany0122-lang.github.io/Pass-people-live-tracking/', 'type': 'link', 'position': 'bottom-right'}],
    'pages/ieicon/6.png': [{'url': 'https://akechany0122-lang.github.io/ieicon-shindan/', 'type': 'link', 'position': 'bottom-right'}],
    'pages/chany/8.png': [{'url': 'https://www.tiktok.com/@chany_arthouse?_r=1&_t=ZS-94EPAUBT6Bt', 'type': 'link', 'position': 'bottom-right'}],
    'pages/susi/5.png': [
        {'url': 'https://www.airbnb.jp/rooms/1265175676912399071?source_impression_id=p3_1772071518_P3_NmkBB2stzZRyK', 'type': 'link', 'position': 'bottom-left'},
        {'url': 'https://www.booking.com/hotel/jp/sushi-art.html?aid=1725679&label=spot-lj0135268&chal_t=1772071515135&force_referer=https%3A%2F%2Fwww.google.com%2F', 'type': 'link', 'position': 'bottom-left'}
    ]
}

output = 'const portfolioData = [\n'
for g in groups:
    for i in range(1, counts[g] + 1):
        filename = f'title{i}.png' if g == 'title' else f'{i}.png'
        groupName = g.capitalize()
        titleName = f'{groupName} Image {i}'
        img_path = f'pages/{g}/{filename}'
        
        item_dict = {
            "group": groupName,
            "title": titleName,
            "subtitle": "",
            "image": img_path,
            "desc": ""
        }
        
        # Add QR codes
        if img_path in qr_map:
            item_dict["qrCodes"] = qr_map[img_path]
            
        if img_path == 'pages/passpeople/8.png':
            item_dict["type"] = "video"
            
        json_str = json.dumps(item_dict, ensure_ascii=False)
        output += f'    {json_str}'
        if not (g == groups[-1] and i == counts[g]):
            output += ',\n'
        else:
            output += '\n'
output += '];\n'

# 2. UPDATE MAIN.JS
with open('main.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace data
content = re.sub(r'const portfolioData = \[.*?\];', output, content, flags=re.DOTALL)

old_generate_dom_start = '''    // 1. Generate Cover Page for FlipBook
    let flipHTML = `
        <div class="page page-right cover">
            <div class="page-content">
                <h1 class="book-title">PORTFOLIO</h1>
                <p class="book-subtitle">Selected Works</p>
            </div>
        </div>
    `;

    // 2. Generate Content Pages
    let currentScrollGroup = null;

    portfolioData.forEach((item, index) => {
        // Side assignment (0 => left, 1 => right...)
        const sideClass = (index + 1) % 2 !== 0 ? 'page-left' : 'page-right';

        let qrOverlay = '';
        if (item.type === 'video' && item.qrImage) {
            qrOverlay = `
                <div class="qr-button" onclick="openVideoModal('${item.videoUrl}')" title="Play Fullscreen Video">
                    <img src="${item.qrImage}" alt="Play Video">
                </div>
            `;
        }'''

new_generate_dom_start = '''    // 1. Start from blank (first item is cover)
    let flipHTML = '';

    // 2. Generate Content Pages
    let currentScrollGroup = null;

    portfolioData.forEach((item, index) => {
        // Since no artificial cover, index 0 is page-right (cover), index 1 is page-left, index 2 is page-right, etc.
        const sideClass = index % 2 === 0 ? 'page-right' : 'page-left';

        let qrOverlayLists = { 'bottom-right': '', 'bottom-left': '' };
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

content = content.replace(old_generate_dom_start, new_generate_dom_start)

# In case there's the old format without `let currentScrollGroup = null;`:
alt_old_generate_dom_start = '''    // 1. Generate Cover Page for FlipBook
    let flipHTML = `
        <div class="page page-right cover">
            <div class="page-content">
                <h1 class="book-title">PORTFOLIO</h1>
                <p class="book-subtitle">Selected Works</p>
            </div>
        </div>
    `;

    // 2. Generate Content Pages
    portfolioData.forEach((item, index) => {
        // Side assignment (0 => left, 1 => right...)
        const sideClass = (index + 1) % 2 !== 0 ? 'page-left' : 'page-right';

        let qrOverlay = '';
        if (item.type === 'video' && item.qrImage) {
            qrOverlay = `
                <div class="qr-button" onclick="openVideoModal('${item.videoUrl}')" title="Play Fullscreen Video">
                    <img src="${item.qrImage}" alt="Play Video">
                </div>
            `;
        }'''

if alt_old_generate_dom_start in content:
    print("WARNING: FOUND ALTERNATE DOM START. NOT EXPECTED.")
    content = content.replace(alt_old_generate_dom_start, new_generate_dom_start)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(content)

