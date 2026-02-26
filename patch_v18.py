import re

# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# Update .reset-leaf to remove hardcoded dimensions and center logic
# We'll control width, height, top, left via JS.
new_leaf_style = """
.reset-leaf {
    position: absolute;
    background: #fff;
    border: 1px solid #eee;
    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    transform-origin: left center;
    /* translate is now handled by the specific top/left from JS */
    pointer-events: none;
    z-index: 10001;
}

@keyframes fake-flip {
    0% { transform: rotateY(0deg); opacity: 1; }
    100% { transform: rotateY(-180deg); opacity: 0; }
}
"""

css_content = re.sub(r'\.reset-leaf \{.*?\}', '.reset-leaf { /* Dynamic */ }', css_content, flags=re.DOTALL)
css_content = re.sub(r'@keyframes fake-flip \{.*?\}', '', css_content, flags=re.DOTALL)
css_content += new_leaf_style

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)


# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Update QR and Button Event Propagation (Aggressive: mousedown, touchstart)
# Helper function to prevent events
stop_events = "event.stopPropagation(); event.preventDefault();"

js_content = js_content.replace(
    'onclick="openVideoModal(\'${qr.url}\'); event.stopPropagation();"',
    'onclick="openVideoModal(\'${qr.url}\'); event.stopPropagation();" onmousedown="event.stopPropagation();" ontouchstart="event.stopPropagation();"'
)

js_content = js_content.replace(
    'onclick="window.open(\'${qr.url}\', \'_blank\'); event.stopPropagation();"',
    'onclick="window.open(\'${qr.url}\', \'_blank\'); event.stopPropagation();" onmousedown="event.stopPropagation();" ontouchstart="event.stopPropagation();"'
)

js_content = js_content.replace(
    'onclick="${action}; event.stopPropagation();"',
    'onclick="${action}; event.stopPropagation();" onmousedown="event.stopPropagation();" ontouchstart="event.stopPropagation();"'
)

# 2. Update flipBackToStart for Dynamic Alignment
old_flip_back = """function flipBackToStart() {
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
    
    // Create 12 "leaves" for a longer, more impactful effect (~2.0s total)
    const leafCount = 12;
    for (let i = 0; i < leafCount; i++) {
        const leaf = document.createElement('div');
        leaf.className = 'reset-leaf';
        // Delay each leaf by 0.1s to spread it over 1.2s + animation duration (0.8s) = 2.0s
        leaf.style.animation = `fake-flip 0.8s ease-in-out ${i * 0.1}s forwards`;
        overlay.appendChild(leaf);
    }
    
    // Turn back in the background mid-animation (around 1s mark)
    setTimeout(() => {
        pageFlip.turnToPage(0);
    }, 1000);

    // Hide overlay after the full 2.0s animation cycle
    setTimeout(() => {
        overlay.style.display = 'none';
        overlay.innerHTML = '';
    }, 2000);
}"""

# New implementation with dynamic bounds
new_flip_back = """function flipBackToStart() {
    if (!pageFlip) return;
    
    const flipBook = document.getElementById('flip-book');
    if (!flipBook) return;

    const rect = flipBook.getBoundingClientRect();
    
    let overlay = document.getElementById('reset-overlay');
    if (!overlay) {
        overlay = document.createElement('div');
        overlay.id = 'reset-overlay';
        document.body.appendChild(overlay);
    }
    
    overlay.innerHTML = '';
    overlay.style.display = 'block';
    
    const leafCount = 12;
    // Each page is half the book width
    const pageW = rect.width / 2;
    const pageH = rect.height;

    for (let i = 0; i < leafCount; i++) {
        const leaf = document.createElement('div');
        leaf.className = 'reset-leaf';
        
        // Match the book exactly
        leaf.style.width = `${pageW}px`;
        leaf.style.height = `${pageH}px`;
        leaf.style.top = `${rect.top}px`;
        leaf.style.left = `${rect.left + pageW}px`; // Starts from the right page / spine
        
        leaf.style.animation = `fake-flip 0.8s ease-in-out ${i * 0.1}s forwards`;
        overlay.appendChild(leaf);
    }
    
    setTimeout(() => {
        pageFlip.turnToPage(0);
    }, 1000);

    setTimeout(() => {
        overlay.style.display = 'none';
        overlay.innerHTML = '';
    }, 2000);
}"""

if old_flip_back in js_content:
    js_content = js_content.replace(old_flip_back, new_flip_back)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)
