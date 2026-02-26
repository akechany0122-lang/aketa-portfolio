import re

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Update Top Nav Gathering to remove TITLE button
old_nav_logic = '''        // B. Top Nav Gathering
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

new_nav_logic = '''        // B. Top Nav Gathering
        if (item.group && !groupStartPages[item.group]) {
            groupStartPages[item.group] = index;
            // Determine nav content: Text for Title, Image logo for others (1-12)
            const groupNames = ["Passpeople", "Jagda", "Ieicon", "Chany", "Susi", "Home", "Natto", "Suihanki", "Ac", "Mikanten", "Palette", "Kimono"];
            let navContent = item.group;
            let groupIndex = groupNames.indexOf(item.group);
            if (groupIndex !== -1) {
                 navContent = `<img src="logo/${groupIndex + 1}.png" class="nav-logo-img" alt="${item.group}">`;
            }
            
            // Remove TITLE button entirely from top UI
            if (item.group !== "Title") {
                 navHTML += `<button class="nav-link" onclick="goToProject('${item.group}', ${index})">${navContent}</button>`;
            }
        }'''

if old_nav_logic in js_content:
    js_content = js_content.replace(old_nav_logic, new_nav_logic)

# 2. Add logos to Grid and Scroll headers
old_grid_scroll_header = '''        if (groupForSpread && groupForSpread !== currentGridGroup) {
            currentGridGroup = groupForSpread;
            gridHTML += `<div class="grid-group-header"><h2>${currentGridGroup}</h2></div>`;
            scrollHTML += `<div class="scroll-group-header"><h2>${currentGridGroup}</h2></div>`;
        }'''

new_grid_scroll_header = '''        if (groupForSpread && groupForSpread !== currentGridGroup) {
            currentGridGroup = groupForSpread;
            const groupNames = ["Passpeople", "Jagda", "Ieicon", "Chany", "Susi", "Home", "Natto", "Suihanki", "Ac", "Mikanten", "Palette", "Kimono"];
            let headerContent = currentGridGroup;
            let groupIndex = groupNames.indexOf(currentGridGroup);
            if (groupIndex !== -1) {
                 headerContent = `<img src="logo/${groupIndex + 1}.png" class="section-logo-img" alt="${currentGridGroup}">`;
            } else if (currentGridGroup === "Title") {
                 headerContent = ""; // Hide text for Title section header as requested
            }
            
            if (headerContent !== "") {
                gridHTML += `<div class="grid-group-header"><h2>${headerContent}</h2></div>`;
                scrollHTML += `<div class="scroll-group-header"><h2>${headerContent}</h2></div>`;
            }
        }'''

if old_grid_scroll_header in js_content:
    js_content = js_content.replace(old_grid_scroll_header, new_grid_scroll_header)

# 3. Add logos to Movie groups
old_movie_header = '''            <div class="movie-group">
                <h3>${group}</h3>'''

new_movie_header = '''            <div class="movie-group">
                <h3>${(()=>{
                    const groupNames = ["Passpeople", "Jagda", "Ieicon", "Chany", "Susi", "Home", "Natto", "Suihanki", "Ac", "Mikanten", "Palette", "Kimono"];
                    let groupIndex = groupNames.indexOf(group);
                    if (groupIndex !== -1) {
                         return `<img src="logo/${groupIndex + 1}.png" class="section-logo-img" alt="${group}">`;
                    }
                    return group;
                })()}</h3>'''

if old_movie_header in js_content:
    js_content = js_content.replace(old_movie_header, new_movie_header)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)


# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# 1. Remove Top Nav Logo grayscale CSS
old_nav_css = """.nav-logo-img {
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
}"""

new_nav_css = """.nav-logo-img {
    height: 24px;   /* Standardize logo heights */
    width: auto;
    display: block; /* Removes baseline gap */
    object-fit: contain;
    transition: transform 0.2s ease, filter 0.2s ease;
}

.nav-link:hover .nav-logo-img {
    transform: scale(1.05);
    filter: brightness(0.8);
}

.section-logo-img {
    height: 35px;
    width: auto;
    object-fit: contain;
    display: inline-block;
}"""

if old_nav_css in css_content:
    css_content = css_content.replace(old_nav_css, new_nav_css)
elif ".section-logo-img" not in css_content:
    css_content += "\n.section-logo-img { height: 35px; width: auto; object-fit: contain; display: inline-block; }\n"

# 2. Slightly shrink QR from 65px to 56px
old_qr = """.qr-button {
    position: absolute;
    width: 65px;
    height: 65px;"""
new_qr = """.qr-button {
    position: absolute;
    width: 56px;
    height: 56px;"""
css_content = css_content.replace(old_qr, new_qr)

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

