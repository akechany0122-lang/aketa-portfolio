import re

# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

reset_animation_styles = """
/* -------------- Smart Reset Animation Overlay -------------- */
#reset-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    z-index: 10001; /* Above almost everything */
    pointer-events: none;
    display: none;
    perspective: 2000px;
}

.reset-leaf {
    position: absolute;
    top: 50%;
    left: 50%;
    width: 40vw;
    height: 60vh;
    background: #fff;
    border: 1px solid #eee;
    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    transform-origin: left center;
    transform: translate(-50%, -50%) rotateY(0deg);
}

@keyframes fake-flip {
    0% { transform: translate(-50%, -50%) rotateY(0deg); opacity: 1; }
    100% { transform: translate(-50%, -50%) rotateY(-180deg); opacity: 0; }
}
"""

if "#reset-overlay" not in css_content:
    css_content += reset_animation_styles

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Replace flipBackToStart with a more optimized version
old_flip_back = """
function flipBackToStart() {
    if (!pageFlip) return;
    const current = pageFlip.getCurrentPageIndex();
    if (current <= 0) return;

    // Fast flip back animation
    let i = current;
    const interval = setInterval(() => {
        if (i <= 0) {
            clearInterval(interval);
            return;
        }
        pageFlip.flipPrev();
        i -= 2; // Flip 2 pages at a time for speed
    }, 100); // 100ms interval for "shuffling" feel
}
"""

new_flip_back = """
function flipBackToStart() {
    if (!pageFlip) return;
    
    // Create overlay container if it doesn't exist
    let overlay = document.getElementById('reset-overlay');
    if (!overlay) {
        overlay = document.createElement('div');
        overlay.id = 'reset-overlay';
        document.body.appendChild(overlay);
    }
    
    overlay.innerHTML = '';
    overlay.style.display = 'block';
    
    // Create 3 "leaves" for the effect
    for (let i = 0; i < 3; i++) {
        const leaf = document.createElement('div');
        leaf.className = 'reset-leaf';
        leaf.style.animation = `fake-flip 0.4s ease-in-out ${i * 0.1}s forwards`;
        overlay.appendChild(leaf);
    }
    
    // Turn back in the background mid-animation
    setTimeout(() => {
        pageFlip.turnToPage(0);
    }, 200);

    // Hide overlay after animation
    setTimeout(() => {
        overlay.style.display = 'none';
        overlay.innerHTML = '';
    }, 800);
}
"""

if old_flip_back in js_content:
    js_content = js_content.replace(old_flip_back, new_flip_back)
elif "function flipBackToStart()" not in js_content:
    js_content += new_flip_back

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)
