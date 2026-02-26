import re

with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# 1. Reposition Top Nav and handle overlap
css_content = re.sub(r'#top-nav \{.*?\}', '''#top-nav {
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
}''', css_content, flags=re.DOTALL)

# 2. Add Spread-based Grid CSS
spread_grid_css = '''
/* -------------- Spread Grid (Index Mode) -------------- */
#grid-container {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); /* More columns, smaller items */
    gap: 2.5rem;
    padding-bottom: 5rem;
}

.grid-spread {
    display: flex;
    aspect-ratio: 1.414 / 0.5; /* Spread aspect ratio */
    cursor: pointer;
    transition: transform 0.2s ease;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    background: #fff;
    padding: 2px;
}

.grid-spread:hover {
    transform: scale(1.05);
    z-index: 5;
}

.mini-page {
    flex: 1;
    overflow: hidden;
    background: #fdfdfd;
    border: 1px solid #eee;
}

.mini-page img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.grid-group-header {
    grid-column: 1 / -1;
    margin-top: 3rem;
    font-size: 1.2rem;
    border-bottom: 2px solid #eee;
    padding-bottom: 0.5rem;
}
'''

css_content = re.sub(r'/\* -------------- 3\. Index Mode \(Grid\) -------------- \*/.*?/\* Grid Group Header \*/.*?\}', spread_grid_css, css_content, flags=re.DOTALL)

# 3. Consolidated Movie View CSS
movie_view_css = '''
/* -------------- Movie View (Consolidated) -------------- */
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
    box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    cursor: pointer;
    transition: transform 0.2s ease;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 1rem;
    text-align: center;
}

.movie-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 25px rgba(0,0,0,0.1);
}

.movie-qr {
    width: 120px;
    height: 120px;
    border: 1px solid #eee;
    padding: 5px;
    border-radius: 8px;
}

.movie-card-title {
    font-size: 0.9rem;
    font-weight: 500;
}
'''

css_content = re.sub(r'/\* -------------- 4\. Movie Mode \(Links & Video\) -------------- \*/.*?/\* Specific precise position overrides \*/', movie_view_css + '\n/* Specific precise position overrides */', css_content, flags=re.DOTALL)

# Fix double #app-container padding-top if exists and adjust
css_content = css_content.replace('#app-container {\n    padding-top: 60px;\n    height: calc(100vh - 60px);\n}', '')

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)
