import re

# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# Refined Door Styles with nobu.png and A3 landscape aspect
refined_door_styles = """
/* -------------- Refined Door Entry Overlay (Final) -------------- */
#door-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background: #f5f5f5;
    z-index: 10002;
    display: flex;
    justify-content: center;
    align-items: center;
    transition: opacity 1s ease, visibility 1s ease;
    perspective: 3000px;
}

#door-overlay.door-open {
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
}

.door-frame {
    width: 95vw;
    max-width: 1200px;
    aspect-ratio: 2.828 / 1; /* Double A3 Landscape Spread */
    display: flex;
    justify-content: flex-end; /* Door starts on the RIGHT page */
    position: relative;
    pointer-events: none; /* Only the body/knob should be clickable */
}

.door-body {
    width: 50%; /* One A3 landscape page */
    height: 100%;
    background: #ffffff;
    background-image: linear-gradient(135deg, #ffffff 0%, #f9f9f9 100%);
    position: relative;
    cursor: pointer;
    transform-origin: left center;
    transition: transform 1.5s cubic-bezier(0.45, 0.05, 0.55, 0.95), box-shadow 1.5s ease;
    box-shadow: 2px 5px 25px rgba(0,0,0,0.1);
    display: flex;
    align-items: center;
    justify-content: flex-end;
    overflow: visible; /* Allow knob to potentially overlap */
    pointer-events: auto;
    border: 1px solid #eee;
}

/* Texture effect to match portfolio paper */
.door-body::after {
    content: '';
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background-image: url('https://www.transparenttextures.com/patterns/paper-fibers.png');
    opacity: 0.1;
    pointer-events: none;
}

#door-overlay.door-animating .door-body {
    transform: rotateY(-180deg);
    box-shadow: 25px 15px 50px rgba(0,0,0,0.2);
}

/* Realistic Silver Knob using nobu.png */
.door-knob-mount {
    margin-right: 12%; /* Positioned on the right side of the leaf */
    width: 100px;
    height: 100px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    z-index: 10;
}

.door-knob {
    width: 80px;
    height: 80px;
    background: url('nobu.png') no-repeat center center;
    background-size: contain;
    filter: drop-shadow(0 4px 10px rgba(0,0,0,0.3));
    transition: transform 0.3s ease;
}

.door-body:hover .door-knob {
    transform: rotate(10deg) scale(1.05);
}
"""

# Replace the existing door style section
if "/* -------------- Refined Door Entry Overlay -------------- */" in css_content:
    parts = css_content.split("/* -------------- Refined Door Entry Overlay -------------- */")
    css_content = parts[0] + refined_door_styles
else:
    css_content += refined_door_styles

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

# ------------- Patch index.html ------------- #
with open('index.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

# Ensure we have the latest door HTML (Keyhole removed as it's in nobu.png likely)
new_door_html = """
    <!-- Door Entry Overlay -->
    <div id="door-overlay">
        <div class="door-frame">
            <div class="door-body" onclick="openDoor()">
                <div class="door-knob-mount">
                    <div class="door-knob"></div>
                </div>
            </div>
        </div>
    </div>
"""

# Replace old door block
if '<div id="door-overlay">' in html_content:
    parts = html_content.split('<!-- Door Entry Overlay -->')
    # Assuming there's something after the door overlay block
    suffix = parts[1].split('</div>\n    </div>', 1)[1]
    html_content = parts[0] + new_door_html + suffix

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

