import re

# ------------- Patch index.html ------------- #
with open('index.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

# Add door overlay right after <body> starts
door_html = """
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

if 'id="door-overlay"' not in html_content:
    html_content = html_content.replace('<body>', '<body>' + door_html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)


# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

door_styles = """
/* -------------- Door Entry Overlay -------------- */
#door-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background: #f0f0f0;
    z-index: 10002; /* Higher than top-nav and reset-overlay */
    display: flex;
    justify-content: center;
    align-items: center;
    transition: opacity 0.8s ease, visibility 0.8s ease;
}

#door-overlay.door-open {
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
}

.door-frame {
    width: 80vw;
    max-width: 900px;
    height: 56.5vw; /* A3 Landscape ratio aspect */
    max-height: 636px;
    background: #e0e0e0;
    padding: 10px;
    box-shadow: inset 0 0 20px rgba(0,0,0,0.1), 0 20px 50px rgba(0,0,0,0.2);
    display: flex;
    justify-content: center;
    align-items: center;
    perspective: 2000px;
}

.door-body {
    width: 100%;
    height: 100%;
    background: #ffffff;
    border: 2px solid #ddd;
    position: relative;
    cursor: pointer;
    transform-origin: left center;
    transition: transform 1.2s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 1.2s ease;
    display: flex;
    justify-content: center;
    align-items: center;
    box-shadow: 2px 0 10px rgba(0,0,0,0.05);
}

#door-overlay.door-animating .door-body {
    transform: rotateY(-110deg);
    box-shadow: 20px 0 40px rgba(0,0,0,0.3);
}

.door-knob {
    width: 40px;
    height: 40px;
    background: radial-gradient(circle at 30% 30%, #ffd700, #b8860b);
    border-radius: 50%;
    box-shadow: 2px 4px 6px rgba(0,0,0,0.3);
    border: 1px solid #8b4513;
    z-index: 5;
    position: relative;
}

.door-label {
    position: absolute;
    bottom: 20%;
    font-size: 0.9rem;
    letter-spacing: 0.3em;
    color: #999;
    font-weight: 300;
}

.door-body:hover {
    background: #fafafa;
}

.door-body:hover .door-knob {
    transform: scale(1.05);
    transition: transform 0.2s ease;
}
"""

if "#door-overlay" not in css_content:
    css_content += door_styles

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)


# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Add openDoor function
open_door_fn = """
function openDoor() {
    const door = document.getElementById('door-overlay');
    if (!door) return;
    
    door.classList.add('door-animating');
    
    setTimeout(() => {
        door.classList.add('door-open');
    }, 600); // Start fading out mid-rotation
}
"""

if "function openDoor()" not in js_content:
    js_content += open_door_fn

# 2. Update flipBackToStart to show door again
# We want the door to reappear when resetting to start for a fresh entry
js_content = js_content.replace(
    "overlay.style.display = 'none';",
    "overlay.style.display = 'none';\n        // Show door again when reset to start\n        const door = document.getElementById('door-overlay');\n        if (door) {\n            door.classList.remove('door-open', 'door-animating');\n        }"
)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)
