import re

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Update flipBackToStart: Increase duration to ~2.0s and leaf count to 12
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
}"""

new_flip_back = """function flipBackToStart() {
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

if old_flip_back in js_content:
    js_content = js_content.replace(old_flip_back, new_flip_back)

# 2. Fix QR Interaction: Add event.stopPropagation()
# Look for: onclick="openVideoModal('${qr.url}')" and onclick="window.open('${qr.url}', '_blank')"
# And also in the createMiniPage helper if it still exists or the manual string generation.
js_content = js_content.replace(
    'onclick="openVideoModal(\'${qr.url}\')"',
    'onclick="openVideoModal(\'${qr.url}\'); event.stopPropagation();"'
)
js_content = js_content.replace(
    'onclick="window.open(\'${qr.url}\', \'_blank\')"',
    'onclick="window.open(\'${qr.url}\', \'_blank\'); event.stopPropagation();"'
)

# Also check for video modal in Movie View card generation
js_content = js_content.replace(
    'onclick="${action}"',
    'onclick="${action}; event.stopPropagation();"'
)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

