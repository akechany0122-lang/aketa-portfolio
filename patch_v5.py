import re

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Update Title in portfolioData to be 3 images
old_title_data = '''    {"group": "Title", "title": "Title", "subtitle": "", "image": "pages/title/title1.png", "desc": ""},'''
new_title_data = '''    {"group": "Title", "title": "Title Image 1", "subtitle": "", "image": "pages/title/title1.png", "desc": ""},
    {"group": "Title", "title": "Title Image 2", "subtitle": "", "image": "pages/title/title2.png", "desc": ""},
    {"group": "Title", "title": "Title Image 3", "subtitle": "", "image": "pages/title/title3.png", "desc": ""},'''
if old_title_data in js_content:
    js_content = js_content.replace(old_title_data, new_title_data)

# 2. Update Top Nav Gathering (Logos instead of text except for Title)
# Currently: navHTML += `<button class="nav-link" onclick="goToProject('${item.group}', ${index})">${item.group}</button>`;
# We'll map to logos 1-12. Passpeople is 1, Kimono is 12 (12 groups total excluding Title/Home, wait, let's map exactly).
# Since it's easier to maintain an index:
nav_logo_logic = '''        // B. Top Nav Gathering
        if (item.group && !groupStartPages[item.group]) {
            groupStartPages[item.group] = index;
            // Determine nav content: Text for Title, Image logo for others (1-12)
            const groupNames = ["Passpeople", "Jagda", "Ieicon", "Chany", "Susi", "Home", "Natto", "Suihanki", "Ac", "Mikanten", "Palette", "Kimono"];
            let navContent = item.group;
            let groupIndex = groupNames.indexOf(item.group);
            if (groupIndex !== -1) {
                 navContent = `<img src="logo/${groupIndex + 1}.png" class="nav-logo-img" alt="${item.group}">`;
            }
            if (item.group !== "Title") {
                 navHTML += `<button class="nav-link" onclick="goToProject('${item.group}', ${index})">${navContent}</button>`;
            } else {
                 navHTML += `<button class="nav-link" onclick="goToProject('${item.group}', ${index})">TITLE</button>`;
            }
        }'''
js_content = re.sub(
    r'        // B\. Top Nav Gathering.*?        }', 
    nav_logo_logic, 
    js_content, 
    flags=re.DOTALL
)

# 3. Fix Fullscreen Reload bug
# Current: window.addEventListener('resize', () => { setTimeout(() => { location.reload() ... }
old_resize = '''    // Window Resize -> Recalculate PageFlip
    let resizeTimer;
    window.addEventListener('resize', () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(() => {
            if (views.flip.classList.contains('active')) {
                // To properly resize PageFlip, easiest is often destroy and recreate or use its update methods if available
                // For robustness here, we'll reload. In prod, pageFlip.update() is preferable.
                location.reload();
            }
        }, 300);
    });'''

new_resize = '''    // Window Resize -> Recalculate PageFlip (Skip if Fullscreen)
    let resizeTimer;
    window.addEventListener('resize', () => {
        // Prevent reload if we are toggling fullscreen
        if (document.fullscreenElement || document.webkitFullscreenElement || document.mozFullScreenElement || document.msFullscreenElement) {
            return;
        }
        
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(() => {
            if (views.flip.classList.contains('active')) {
                // In production, calling pageFlip.update() is better, but reloading works for robust resizing here.
                location.reload();
            }
        }, 400); // Debounce longer
    });'''

if old_resize in js_content:
    js_content = js_content.replace(old_resize, new_resize)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)


# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# 1. Enlarge QR codes (to 65px)
old_qr = """.qr-button {
    position: absolute;
    width: 50px;
    height: 50px;"""
new_qr = """.qr-button {
    position: absolute;
    width: 65px;
    height: 65px;"""
css_content = css_content.replace(old_qr, new_qr)

# 2. Slim down Right UI Toolbar
old_toolbar = """#toolbar {
    position: fixed;
    right: 1.5vw; /* Changed from 2rem to 1.5vw to push closer to edge */
    top: 50%;
    transform: translateY(-50%);
    background: var(--toolbar-bg);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    padding: 1rem 0.5rem;
    border-radius: 30px;
    display: flex;
    flex-direction: column;
    gap: 1rem;
    box-shadow: var(--toolbar-shadow);
    z-index: 100;
}

.tool-btn {
    width: 40px;
    height: 40px;
    border-radius: 50%;"""

new_toolbar = """#toolbar {
    position: fixed;
    right: 1.5vw;
    top: 50%;
    transform: translateY(-50%);
    background: var(--toolbar-bg);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    padding: 0.8rem 0.3rem; /* Thinner padding */
    border-radius: 20px;    /* Tighter radius */
    display: flex;
    flex-direction: column;
    gap: 0.8rem; /* Smaller gap */
    box-shadow: var(--toolbar-shadow);
    z-index: 100;
}

.tool-btn {
    width: 32px; /* Smaller icon buttons */
    height: 32px;
    font-size: 0.95rem; /* Slightly smaller icons */
    border-radius: 50%;"""
css_content = css_content.replace(old_toolbar, new_toolbar)

# 3. Add Top Nav Logo CSS
nav_logo_css = """
.nav-logo-img {
    height: 24px;   /* Standardize logo heights */
    width: auto;
    display: block; /* Removes baseline gap */
    object-fit: contain;
    filter: grayscale(100%) opacity(70%); /* Optional: Make them blend in nicely */
    transition: filter 0.2s ease, transform 0.2s ease;
}

.nav-link:hover .nav-logo-img {
    filter: grayscale(0%) opacity(100%);
    transform: scale(1.05);
}
"""
if ".nav-logo-img {" not in css_content:
    css_content += nav_logo_css


with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

