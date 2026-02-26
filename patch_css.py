import re

with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# 1. Update #top-nav (Move back to center horizontal)
old_top_nav = """/* -------------- Top Navigation -------------- */
#top-nav {
    position: fixed;
    top: 1rem;
    right: 5rem; /* Moved from center/left to right */
    max-width: 400px;
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(10px);
    z-index: 200;
    display: flex;
    flex-wrap: wrap;
    justify-content: flex-end;
    gap: 0.8rem;
    padding: 0.8rem;
    border-radius: 12px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.05);
}"""

new_top_nav = """/* -------------- Top Navigation -------------- */
#top-nav {
    position: fixed;
    top: 1rem;
    left: 50%;
    transform: translateX(-50%);
    max-width: 90%;
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(10px);
    z-index: 200;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 1.5rem;
    padding: 0.8rem 2rem;
    border-radius: 30px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.05);
}"""
css_content = css_content.replace(old_top_nav, new_top_nav)


# 2. Update #toolbar (Move further right)
old_toolbar = """/* -------------- Toolbar -------------- */
#toolbar {
    position: fixed;
    right: 2rem;
    top: 50%;"""

new_toolbar = """/* -------------- Toolbar -------------- */
#toolbar {
    position: fixed;
    right: 1.5vw; /* Changed from 2rem to 1.5vw to push closer to edge */
    top: 50%;"""
css_content = css_content.replace(old_toolbar, new_toolbar)


# 3. Add styles for the new .scroll-spread elements and update .mini-page for both Grid and Scroll
scroll_spread_styles = """
/* -------------- New Scroll Spread Styles -------------- */
.scroll-spread {
    display: flex;
    aspect-ratio: 1.414 / 0.5; /* Spread aspect ratio */
    cursor: pointer;
    transition: transform 0.2s ease;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    background: #fff;
    padding: 2px;
    width: 100%; /* Take full width of scroll container */
}

.scroll-spread:hover {
    transform: scale(1.02);
    z-index: 5;
}

#scroll-container {
    max-width: 800px; /* Reduced from 1200px to make spreads compact */
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 2rem;
}

/* Ensure mini-page can handle QR positions relatively */
.mini-page {
    flex: 1;
    overflow: hidden;
    background: #fdfdfd;
    border: 1px solid #eee;
    position: relative; /* CRITICAL FOR QR OVERLAYS in Grid/Scroll */
}
"""

if "/* -------------- New Scroll Spread Styles -------------- */" not in css_content:
    css_content += scroll_spread_styles


with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

