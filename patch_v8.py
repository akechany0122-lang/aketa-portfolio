import re

# ------------- Patch main.js ------------- #
with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Update portfolioData with labels
replacements = [
    (r'("title": "Passpeople Image 8".*?"qrCodes": \[{ "url": "pages/passpeople/video.mp4", "type": "video", "position": "bottom-left-aligned")',
     r'\1, "label": "Movie1,2"'),
    (r'("title": "Passpeople Image 12".*?"qrCodes": \[{ "url": "https://akechany0122-lang.github.io/Pass-people-live-tracking/", "type": "link", "position": "bottom-left-aligned")',
     r'\1, "label": "Live tracking"'),
    (r'("title": "Ieicon Image 6".*?"qrCodes": \[{ "url": "https://akechany0122-lang.github.io/ieicon-shindan/", "type": "link", "position": "bottom-center-left-aligned")',
     r'\1, "label": "家アイコン診断"'),
    (r'("title": "Chany Image 8".*?"qrCodes": \[{ "url": "https://www.tiktok.com/@chany_arthouse\?_r=1&_t=ZS-94EPAUBT6Bt", "type": "link", "position": "bottom-center-left-aligned")',
     r'\1, "label": "Chany TikTok"'),
    (r'("title": "Susi Image 5".*?"qrCodes": \[{ "url": "https://www.airbnb.jp/rooms/1265175676912399071\?source_impression_id=p3_1772071518_P3_NmkBB2stzZRyK", "type": "link", "position": "bottom-center-right-aligned-1" })',
     r'\1.replace("}", \', "label": "寿司アートホテル airbnb" }\')'), # Using re.sub with complex objects needs care
]

# Manual string replacements for reliable data updates
js_content = js_content.replace(
    '{ "url": "pages/passpeople/video.mp4", "type": "video", "position": "bottom-left-aligned" }',
    '{ "url": "pages/passpeople/video.mp4", "type": "video", "position": "bottom-left-aligned", "label": "Movie1,2" }'
)
js_content = js_content.replace(
    '{ "url": "https://akechany0122-lang.github.io/Pass-people-live-tracking/", "type": "link", "position": "bottom-left-aligned" }',
    '{ "url": "https://akechany0122-lang.github.io/Pass-people-live-tracking/", "type": "link", "position": "bottom-left-aligned", "label": "Live tracking" }'
)
js_content = js_content.replace(
    '{ "url": "https://akechany0122-lang.github.io/ieicon-shindan/", "type": "link", "position": "bottom-center-left-aligned" }',
    '{ "url": "https://akechany0122-lang.github.io/ieicon-shindan/", "type": "link", "position": "bottom-center-left-aligned", "label": "家アイコン診断" }'
)
js_content = js_content.replace(
    '{ "url": "https://www.tiktok.com/@chany_arthouse?_r=1&_t=ZS-94EPAUBT6Bt", "type": "link", "position": "bottom-center-left-aligned" }',
    '{ "url": "https://www.tiktok.com/@chany_arthouse?_r=1&_t=ZS-94EPAUBT6Bt", "type": "link", "position": "bottom-center-left-aligned", "label": "Chany TikTok" }'
)
js_content = js_content.replace(
    '{ "url": "https://www.airbnb.jp/rooms/1265175676912399071?source_impression_id=p3_1772071518_P3_NmkBB2stzZRyK", "type": "link", "position": "bottom-center-right-aligned-1" }',
    '{ "url": "https://www.airbnb.jp/rooms/1265175676912399071?source_impression_id=p3_1772071518_P3_NmkBB2stzZRyK", "type": "link", "position": "bottom-center-right-aligned-1", "label": "寿司アートホテル airbnb" }'
)
js_content = js_content.replace(
    '{ "url": "https://www.booking.com/hotel/jp/sushi-art.html?aid=1725679&label=spot-lj0135268&chal_t=1772071515135&force_referer=https%3A%2F%2Fwww.google.com%2F", "type": "link", "position": "bottom-center-right-aligned-2" }',
    '{ "url": "https://www.booking.com/hotel/jp/sushi-art.html?aid=1725679&label=spot-lj0135268&chal_t=1772071515135&force_referer=https%3A%2F%2Fwww.google.com%2F", "type": "link", "position": "bottom-center-right-aligned-2", "label": "寿司アートホテル Booking.com" }'
)
js_content = js_content.replace(
    '{ "url": "pages/palette/movie1.mp4", "type": "video", "position": "bottom-center-right-aligned-1" }',
    '{ "url": "pages/palette/movie1.mp4", "type": "video", "position": "bottom-center-right-aligned-1", "label": "Movie1" }'
)
js_content = js_content.replace(
    '{ "url": "pages/palette/movie2.mp4", "type": "video", "position": "bottom-center-right-aligned-2" }',
    '{ "url": "pages/palette/movie2.mp4", "type": "video", "position": "bottom-center-right-aligned-2", "label": "Movie2" }'
)

# 2. Update Movie Data Aggregation Logic in generateDOM
# Pass item.image as thumbnail
old_agg = '''        // D. Aggregating Movie Data
        if (item.qrCodes || item.type === "video") {
            if (!movieGroups[item.group]) movieGroups[item.group] = [];
            if (item.qrCodes) {
                item.qrCodes.forEach(q => movieGroups[item.group].push({ ...q, title: item.title }));
            } else if (item.type === "video") {
                movieGroups[item.group].push({ url: item.videoUrl, type: "video", title: item.title });
            }
        }'''

new_agg = '''        // D. Aggregating Movie Data
        if (item.qrCodes || item.type === "video") {
            if (!movieGroups[item.group]) movieGroups[item.group] = [];
            if (item.qrCodes) {
                item.qrCodes.forEach(q => movieGroups[item.group].push({ ...q, title: item.title, thumbnail: item.image }));
            } else if (item.type === "video") {
                movieGroups[item.group].push({ url: item.videoUrl, type: "video", title: item.title, thumbnail: item.image });
            }
        }'''

js_content = js_content.replace(old_agg, new_agg)

# 3. Update Movie Card HTML Generation
old_card = '''                return `
                            <div class="movie-card" onclick="${action}">
                                <img src="${qrImgStr}" class="movie-qr">
                                <div class="movie-info">
                                    <div class="movie-card-title"><i class="fa-solid ${icon}"></i> ${m.title}</div>
                                </div>
                            </div>
                        `;'''

new_card = '''                const displayTitle = m.label || m.title;
                return `
                            <div class="movie-card" onclick="${action}">
                                <div class="movie-thumbnail-container">
                                    <img src="${m.thumbnail}" class="movie-thumbnail" loading="lazy">
                                    <div class="movie-qr-mini-overlay">
                                        <img src="${qrImgStr}">
                                    </div>
                                </div>
                                <div class="movie-info">
                                    <div class="movie-card-title"><i class="fa-solid ${icon}"></i> ${displayTitle}</div>
                                </div>
                            </div>
                        `;'''

js_content = js_content.replace(old_card, new_card)

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)


# ------------- Patch style.css ------------- #
with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# Update Movie View Styles
movie_view_styles = """
/* -------------- Movie View (Updated with Thumbnails) -------------- */
.movie-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); /* Wider for thumbnails */
    gap: 2.5rem;
}

.movie-card {
    background: #fff;
    border-radius: 16px;
    padding: 0; /* Remove padding to let thumbnail cover top */
    overflow: hidden;
    box-shadow: 0 10px 30px rgba(0,0,0,0.08);
    cursor: pointer;
    transition: all 0.3s ease;
    display: flex;
    flex-direction: column;
    align-items: stretch;
    text-align: left;
}

.movie-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 15px 40px rgba(0,0,0,0.12);
}

.movie-thumbnail-container {
    position: relative;
    width: 100%;
    aspect-ratio: 16 / 9;
    background: #eee;
}

.movie-thumbnail {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.movie-qr-mini-overlay {
    position: absolute;
    bottom: 0.8rem;
    right: 0.8rem;
    width: 60px;
    height: 60px;
    background: #fff;
    border-radius: 8px;
    padding: 4px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.2);
}

.movie-qr-mini-overlay img {
    width: 100%;
    height: 100%;
    display: block;
}

.movie-info {
    padding: 1.2rem;
}

.movie-card-title {
    font-size: 1rem;
    font-weight: 500;
    color: #333;
    display: flex;
    align-items: center;
    gap: 0.6rem;
}

.movie-card-title i {
    font-size: 0.9rem;
    color: #888;
}
"""

# Replace old movie-card styles
old_movie_section_start = "/* -------------- Movie View (Consolidated) -------------- */"
if old_movie_section_start in css_content:
    # Need to find where it ends or just append and rely on specificity or replacement
    # Simpler to replace the specific blocks if possible
    pass

# Direct replacement of the old block
old_movie_block = """/* -------------- Movie View (Consolidated) -------------- */
#movie-container {
    display: flex;
    flex-direction: column;
    gap: 4rem;
    padding: 2rem;
}

.movie-group h3 {
    font-size: 1.8rem;
    margin-bottom: 2rem;
    border-bottom: 1px solid #ddd;
    padding-bottom: 1rem;
}

.movie-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
    gap: 2rem;
}

.movie-card {
    background: #fff;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
    cursor: pointer;
    transition: transform 0.2s ease;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 1rem;
    text-align: center;
}"""

if old_movie_block in css_content:
    css_content = css_content.replace(old_movie_block, movie_view_styles)
else:
    # If not exact, just append the new styles to override
    css_content += movie_view_styles

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

