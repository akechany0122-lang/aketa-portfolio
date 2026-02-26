import re

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Add flipBackToStart function
flip_back_fn = """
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

if "function flipBackToStart()" not in js_content:
    js_content += flip_back_fn

# 2. Update reset click handler to use flipBackToStart
js_content = js_content.replace(
    'onclick="if(pageFlip) pageFlip.turnToPage(0); event.stopPropagation();"',
    'onclick="flipBackToStart(); event.stopPropagation();"'
)
js_content = js_content.replace(
    'onclick="if(pageFlip) pageFlip.turnToPage(0);"',
    'onclick="flipBackToStart();"'
)

# 3. Filter portfolioData for Grid and Scroll views
# We need to modify the loop that builds spreads for Grid/Scroll
old_spread_loop_start = '    const spreads = [];\n    spreads.push({ left: null, right: { item: portfolioData[0], index: 0 } });'
new_spread_loop_start = """    // Filter out extra pages (reset/blank) for Grid and Scroll views
    const displayData = portfolioData.filter(item => !item.isExtra);

    const spreads = [];
    if (displayData.length > 0) {
        spreads.push({ left: null, right: { item: displayData[0], index: 0 } });
    }
    for (let i = 1; i < displayData.length; i += 2) {
        spreads.push({
            left: { item: displayData[i], index: i },
            right: displayData[i + 1] ? { item: displayData[i + 1], index: i + 1 } : null
        });
    }"""

# Need to be very careful with the replacement to not break the rest of the loop
# Let's find the exact block
old_block = """    const spreads = [];
    spreads.push({ left: null, right: { item: portfolioData[0], index: 0 } });
    for (let i = 1; i < portfolioData.length; i += 2) {
        spreads.push({
            left: { item: portfolioData[i], index: i },
            right: portfolioData[i + 1] ? { item: portfolioData[i + 1], index: i + 1 } : null
        });
    }"""

if old_block in js_content:
    js_content = js_content.replace(old_block, new_spread_loop_start)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

