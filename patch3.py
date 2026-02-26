import re
import json

with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. GENERATE NEW DATA (Update URLs and Class names)
groups = ['title', 'passpeople', 'jagda', 'ieicon', 'chany', 'susi', 'home', 'natto', 'suihanki', 'ac', 'mikanten', 'palette', 'kimono']
counts = { 'title': 3, 'passpeople': 12, 'jagda': 4, 'ieicon': 8, 'chany': 10, 'susi': 10, 'home': 8, 'natto': 8, 'suihanki': 8, 'ac': 4, 'mikanten': 8, 'palette': 6, 'kimono': 6 }

qr_map = {
    # passpeople 8, 12: 画面のテキストと底面を合わせて左下配置
    'pages/passpeople/8.png': [{'url': 'pages/passpeople/video.mp4', 'type': 'video', 'position': 'bottom-left-aligned'}],
    'pages/passpeople/12.png': [{'url': 'https://akechany0122-lang.github.io/Pass-people-live-tracking/', 'type': 'link', 'position': 'bottom-left-aligned'}],
    
    # ieicon 6, chany 8: 画面のテキストと左の面を合わせて中央の下部に配置
    'pages/ieicon/6.png': [{'url': 'https://akechany0122-lang.github.io/ieicon-shindan/', 'type': 'link', 'position': 'bottom-center-left-aligned'}],
    'pages/chany/8.png': [{'url': 'https://www.tiktok.com/@chany_arthouse?_r=1&_t=ZS-94EPAUBT6Bt', 'type': 'link', 'position': 'bottom-center-left-aligned'}],

    # susi 5, palette 5: 画面のテキストと右の面を合わせて中央の下部に配置
    'pages/susi/5.png': [
        {'url': 'https://www.airbnb.jp/rooms/1265175676912399071?source_impression_id=p3_1772071518_P3_NmkBB2stzZRyK', 'type': 'link', 'position': 'bottom-center-right-aligned-1'},
        {'url': 'https://www.booking.com/hotel/jp/sushi-art.html?aid=1725679&label=spot-lj0135268&chal_t=1772071515135&force_referer=https%3A%2F%2Fwww.google.com%2F', 'type': 'link', 'position': 'bottom-center-right-aligned-2'}
    ],
    'pages/palette/5.png': [
        {'url': 'pages/palette/movie1.mp4', 'type': 'video', 'position': 'bottom-center-right-aligned-1'},
        {'url': 'pages/palette/movie2.mp4', 'type': 'video', 'position': 'bottom-center-right-aligned-2'}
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
            
        json_str = json.dumps(item_dict, ensure_ascii=False)
        output += f'    {json_str}'
        if not (g == groups[-1] and i == counts[g]):
            output += ',\n'
        else:
            output += '\n'
output += '];\n'

# Replace portfolioData array
js_content = re.sub(r'const portfolioData = \[.*?\];', output, js_content, flags=re.DOTALL)

# 2. Fix Fullscreen Logic
old_fs_logic = '''function toggleFullscreen() {
    if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen().catch((err) => {
            console.error(`Error attempting to enable fullscreen: ${err.message} (${err.name})`);
        });
        btns.fullscreen.innerHTML = '<i class="fa-solid fa-compress"></i>';
    } else {
        document.exitFullscreen();
        btns.fullscreen.innerHTML = '<i class="fa-solid fa-expand"></i>';
    }
}'''

new_fs_logic = '''function toggleFullscreen() {
    if (!document.fullscreenElement && !document.mozFullScreenElement && !document.webkitFullscreenElement && !document.msFullscreenElement) {
        const elem = document.documentElement;
        if (elem.requestFullscreen) {
            elem.requestFullscreen();
        } else if (elem.webkitRequestFullscreen) { /* Safari */
            elem.webkitRequestFullscreen();
        } else if (elem.msRequestFullscreen) { /* IE11 */
            elem.msRequestFullscreen();
        } else if (elem.mozRequestFullScreen) { /* Firefox */
            elem.mozRequestFullScreen();
        }
        btns.fullscreen.innerHTML = '<i class="fa-solid fa-compress"></i>';
    } else {
        if (document.exitFullscreen) {
            document.exitFullscreen();
        } else if (document.webkitExitFullscreen) { /* Safari */
            document.webkitExitFullscreen();
        } else if (document.msExitFullscreen) { /* IE11 */
            document.msExitFullscreen();
        } else if (document.mozCancelFullScreen) { /* Firefox */
            document.mozCancelFullScreen();
        }
        btns.fullscreen.innerHTML = '<i class="fa-solid fa-expand"></i>';
    }
}'''

js_content = js_content.replace(old_fs_logic, new_fs_logic)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

