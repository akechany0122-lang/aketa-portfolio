import re

# Load generated data
with open('generated_data.txt', 'r') as f:
    data_str = f.read().strip()

# Read main.js
with open('main.js', 'r') as f:
    content = f.read()

# Replace portfolioData array
content = re.sub(r'const portfolioData = \[.*?\];', data_str, content, flags=re.DOTALL)

# Insert the tracking variables
content = content.replace(
    '''    // 2. Generate Content Pages
    portfolioData.forEach((item, index) => {''',
    '''    // 2. Generate Content Pages
    let currentScrollGroup = null;

    portfolioData.forEach((item, index) => {'''
)

# Insert the group headers in the loop
replacement_loop = '''        // --- Scroll Mode Content ---
        if (item.group && item.group !== currentScrollGroup) {
            currentScrollGroup = item.group;
            const scrollGroupHTML = `<div class="scroll-group-header"><h2>${currentScrollGroup}</h2></div>`;
            scrollContainer.insertAdjacentHTML('beforeend', scrollGroupHTML);
            
            const gridGroupHTML = `<div class="grid-group-header"><h2>${currentScrollGroup}</h2></div>`;
            gridContainer.insertAdjacentHTML('beforeend', gridGroupHTML);
        }

        const scrollHTML = `
            <article class="scroll-item">
                <div class="scroll-image-container" style="position:relative;">
                    <img src="${item.image}" alt="${item.title}" loading="lazy">
                    ${qrOverlay}
                </div>
                <div class="scroll-text">
                    <h2>${item.title} <span style="font-size: 0.9rem; color: #888; margin-left:1rem;">${item.subtitle}</span></h2>
                    <p>${item.desc}</p>
                </div>
            </article>
        `;'''

content = content.replace(
    '''        // --- Scroll Mode Content ---
        const scrollHTML = `
            <article class="scroll-item">
                <div class="scroll-image-container" style="position:relative;">
                    <img src="${item.image}" alt="${item.title}" loading="lazy">
                    ${qrOverlay}
                </div>
                <div class="scroll-text">
                    <h2>${item.title} <span style="font-size: 0.9rem; color: #888; margin-left:1rem;">${item.subtitle}</span></h2>
                    <p>${item.desc}</p>
                </div>
            </article>
        `;''',
    replacement_loop
)

with open('main.js', 'w') as f:
    f.write(content)

