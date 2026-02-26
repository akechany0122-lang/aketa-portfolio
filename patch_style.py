import re

with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# 1. Update QR code positions
old_qr_overrides = '''/* Specific position overrides */
.qr-bottom-left {
    bottom: 5%;
    left: 5%;
}

.qr-custom-existing {
    /* To be placed exactly at the previous default position */
    bottom: 5%;
    right: 5%;
}

.qr-custom-existing-1 {
    /* First of two QR codes at the existing right position */
    bottom: 5%;
    right: calc(5% + 75px);
}

.qr-custom-existing-2 {
    /* Second of two QR codes at the existing right position */
    bottom: 5%;
    right: 5%;
}'''

new_qr_overrides = '''/* Specific position overrides (moved inward to avoid page flip zones) */
.qr-bottom-left {
    bottom: 8%;
    left: 12%;
}

.qr-custom-existing {
    /* To be placed exactly at the previous default position, moved inward */
    bottom: 8%;
    right: 12%;
}

.qr-custom-existing-1 {
    /* First of two QR codes at the existing right position */
    bottom: 8%;
    right: calc(12% + 75px);
}

.qr-custom-existing-2 {
    /* Second of two QR codes at the existing right position */
    bottom: 8%;
    right: 12%;
}'''

css_content = css_content.replace(old_qr_overrides, new_qr_overrides)

# 2. Add Top Navigation CSS
top_nav_css = '''
/* -------------- Top Navigation -------------- */
#top-nav {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    z-index: 100;
    display: flex;
    justify-content: center;
    gap: 1.5rem;
    padding: 1rem 2rem;
    box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    overflow-x: auto;
    white-space: nowrap;
}

.nav-link {
    background: none;
    border: none;
    font-size: 0.9rem;
    font-weight: 500;
    color: #555;
    cursor: pointer;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    transition: color 0.2s ease;
}

.nav-link:hover {
    color: #000;
}

/* Adjust app-container to account for top nav */
#app-container {
    padding-top: 60px;
    height: calc(100vh - 60px);
}
'''

if '#top-nav' not in css_content:
    css_content = css_content.replace('/* App Container */', top_nav_css + '\n/* App Container */')

# 3. Compact Scroll Mode CSS
old_scroll_css = '''#scroll-container {
    max-width: 1200px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 6rem;
}'''

new_scroll_css = '''#scroll-container {
    max-width: 800px; /* Made more compact from 1200px */
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 3rem; /* Reduced gap */
}'''

css_content = css_content.replace(old_scroll_css, new_scroll_css)

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)
