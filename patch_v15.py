import re

# ------------- Patch index.html ------------- #
with open('index.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

# Update door HTML: Remove ENTER label
old_door_html = """
    <!-- Door Entry Overlay -->
    <div id="door-overlay">
        <div class="door-frame">
            <div class="door-body" onclick="openDoor()">
                <div class="door-knob"></div>
                <div class="door-label">ENTER</div>
            </div>
        </div>
    </div>
"""

new_door_html = """
    <!-- Door Entry Overlay -->
    <div id="door-overlay">
        <div class="door-frame">
            <div class="door-body" onclick="openDoor()">
                <div class="door-knob-mount">
                    <div class="door-knob">
                        <div class="knob-keyhole"></div>
                    </div>
                </div>
            </div>
        </div>
    </div>
"""

if old_door_html in html_content:
    html_content = html_content.replace(old_door_html, new_door_html)
elif '<div id="door-overlay">' not in html_content:
    # Backup if previous patch wasn't exactly that
    html_content = html_content.replace('<body>', '<body>' + new_door_html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)


# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# Replace Door Styles with the refined version
new_door_styles = """
/* -------------- Refined Door Entry Overlay -------------- */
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
    width: 90vw;
    max-width: 1000px;
    height: 63.6vw; /* 1.414 aspect ratio */
    max-height: 707px;
    display: flex;
    justify-content: flex-end; /* Initially aligned to right */
    position: relative;
}

.door-body {
    width: 50%; /* Front cover size */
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
    overflow: hidden;
}

/* Texture effect */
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

/* Realistic Silver Knob */
.door-knob-mount {
    margin-right: 12%; /* Positioned on the right */
    width: 80px;
    height: 80px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    z-index: 10;
}

.door-knob {
    width: 60px;
    height: 60px;
    background: conic-gradient(
        from 0deg,
        #e0e0e0, #ffffff, #dcdcdc, #b0b0b0, #ffffff, #dcdcdc, #e0e0e0
    );
    border-radius: 50%;
    box-shadow: 
        inset 0 0 10px rgba(255,255,255,0.8),
        0 4px 10px rgba(0,0,0,0.3);
    border: 1px solid #ccc;
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    transition: transform 0.3s ease;
}

.knob-keyhole {
    width: 14px;
    height: 18px;
    background: #333;
    clip-path: polygon(30% 0%, 70% 0%, 100% 100%, 0% 100%);
    border-radius: 2px;
    opacity: 0.8;
}

.door-body:hover .door-knob {
    transform: rotate(15deg) scale(1.05);
}
"""

# Find the old door section and replace
old_door_style_section = r'/\* -------------- Door Entry Overlay -------------- \*/.*?\}\n'
css_content = re.sub(old_door_style_section, reset_animation_styles + door_view_styles if 'door_view_styles' in locals() else "", css_content, flags=re.DOTALL)

# Let's be safer and just append if we can't find it exactly, or replace the whole bottom.
# Actually I'll just clear the old one manually in the script.
if "/* -------------- Door Entry Overlay -------------- */" in css_content:
    parts = css_content.split("/* -------------- Door Entry Overlay -------------- */")
    css_content = parts[0] + new_door_styles
else:
    css_content += new_door_styles

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)


# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# Update openDoor: Adjust timing for 180deg flip
old_opendoor = """function openDoor() {
    const door = document.getElementById('door-overlay');
    if (!door) return;
    
    door.classList.add('door-animating');
    
    setTimeout(() => {
        door.classList.add('door-open');
    }, 600); // Start fading out mid-rotation
}"""

new_opendoor = """function openDoor() {
    const door = document.getElementById('door-overlay');
    if (!door) return;
    
    // Prevent multiple clicks
    if (door.classList.contains('door-animating')) return;

    door.classList.add('door-animating');
    
    // Smooth transition: Wait for 180deg flip (1.5s in CSS)
    setTimeout(() => {
        door.classList.add('door-open');
    }, 1200); 
}"""

if old_opendoor in js_content:
    js_content = js_content.replace(old_opendoor, new_opendoor)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)
