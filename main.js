// ==========================================
// Portfolio Data Source
// ==========================================
// ユーザーが書き換えることで作品を反映できる配列
const portfolioData = [
    { "group": "Title", "title": "Title Image 1", "subtitle": "", "image": "pages/title/title1.webp", "desc": "" },
    { "group": "Title", "title": "Title Image 2", "subtitle": "", "image": "pages/title/title2.webp", "desc": "" },
    { "group": "Title", "title": "Title Image 3", "subtitle": "", "image": "pages/title/title3.webp", "desc": "" },
    { "group": "Passpeople", "title": "Passpeople Image 1", "subtitle": "", "image": "pages/passpeople/1.webp", "desc": "" },
    { "group": "Passpeople", "title": "Passpeople Image 2", "subtitle": "", "image": "pages/passpeople/2.webp", "desc": "" },
    { "group": "Passpeople", "title": "Passpeople Image 3", "subtitle": "", "image": "pages/passpeople/3.webp", "desc": "" },
    { "group": "Passpeople", "title": "Passpeople Image 4", "subtitle": "", "image": "pages/passpeople/4.webp", "desc": "" },
    { "group": "Passpeople", "title": "Passpeople Image 5", "subtitle": "", "image": "pages/passpeople/5.webp", "desc": "" },
    { "group": "Passpeople", "title": "Passpeople Image 6", "subtitle": "", "image": "pages/passpeople/6.webp", "desc": "" },
    { "group": "Passpeople", "title": "Passpeople Image 7", "subtitle": "", "image": "pages/passpeople/7.webp", "desc": "" },
    { "group": "Passpeople", "title": "Passpeople Image 8", "subtitle": "", "image": "pages/passpeople/8.webp", "desc": "", "qrCodes": [{ "url": "pages/passpeople/video.mp4", "type": "video", "position": "bottom-left-aligned", "label": "Movie1,2" }] },
    { "group": "Passpeople", "title": "Passpeople Image 9", "subtitle": "", "image": "pages/passpeople/9.webp", "desc": "" },
    { "group": "Passpeople", "title": "Passpeople Image 10", "subtitle": "", "image": "pages/passpeople/10.webp", "desc": "" },
    { "group": "Passpeople", "title": "Passpeople Image 11", "subtitle": "", "image": "pages/passpeople/11.webp", "desc": "" },
    { "group": "Passpeople", "title": "Passpeople Image 12", "subtitle": "", "image": "pages/passpeople/12.webp", "desc": "", "qrCodes": [{ "url": "https://akechany0122-lang.github.io/Pass-people-live-tracking/", "type": "link", "position": "bottom-left-aligned", "label": "Live tracking" }] },
    { "group": "Jagda", "title": "Jagda Image 1", "subtitle": "", "image": "pages/jagda/1.webp", "desc": "" },
    { "group": "Jagda", "title": "Jagda Image 2", "subtitle": "", "image": "pages/jagda/2.webp", "desc": "" },
    { "group": "Jagda", "title": "Jagda Image 3", "subtitle": "", "image": "pages/jagda/3.webp", "desc": "" },
    { "group": "Jagda", "title": "Jagda Image 4", "subtitle": "", "image": "pages/jagda/4.webp", "desc": "" },
    { "group": "Ieicon", "title": "Ieicon Image 1", "subtitle": "", "image": "pages/ieicon/1.webp", "desc": "" },
    { "group": "Ieicon", "title": "Ieicon Image 2", "subtitle": "", "image": "pages/ieicon/2.webp", "desc": "" },
    { "group": "Ieicon", "title": "Ieicon Image 3", "subtitle": "", "image": "pages/ieicon/3.webp", "desc": "" },
    { "group": "Ieicon", "title": "Ieicon Image 4", "subtitle": "", "image": "pages/ieicon/4.webp", "desc": "" },
    { "group": "Ieicon", "title": "Ieicon Image 5", "subtitle": "", "image": "pages/ieicon/5.webp", "desc": "" },
    { "group": "Ieicon", "title": "Ieicon Image 6", "subtitle": "", "image": "pages/ieicon/6.webp", "desc": "", "qrCodes": [{ "url": "https://akechany0122-lang.github.io/ieicon-shindan/", "type": "link", "position": "bottom-center-left-aligned", "label": "家アイコン診断" }] },
    { "group": "Ieicon", "title": "Ieicon Image 7", "subtitle": "", "image": "pages/ieicon/7.webp", "desc": "" },
    { "group": "Ieicon", "title": "Ieicon Image 8", "subtitle": "", "image": "pages/ieicon/8.webp", "desc": "" },
    { "group": "Chany", "title": "Chany Image 1", "subtitle": "", "image": "pages/chany/1.webp", "desc": "" },
    { "group": "Chany", "title": "Chany Image 2", "subtitle": "", "image": "pages/chany/2.webp", "desc": "" },
    { "group": "Chany", "title": "Chany Image 3", "subtitle": "", "image": "pages/chany/3.webp", "desc": "" },
    { "group": "Chany", "title": "Chany Image 4", "subtitle": "", "image": "pages/chany/4.webp", "desc": "" },
    { "group": "Chany", "title": "Chany Image 5", "subtitle": "", "image": "pages/chany/5.webp", "desc": "" },
    { "group": "Chany", "title": "Chany Image 6", "subtitle": "", "image": "pages/chany/6.webp", "desc": "" },
    { "group": "Chany", "title": "Chany Image 7", "subtitle": "", "image": "pages/chany/7.webp", "desc": "" },
    { "group": "Chany", "title": "Chany Image 8", "subtitle": "", "image": "pages/chany/8.webp", "desc": "", "qrCodes": [{ "url": "https://www.tiktok.com/@chany_arthouse?_r=1&_t=ZS-94EPAUBT6Bt", "type": "link", "position": "bottom-center-left-aligned", "label": "Chany TikTok" }] },
    { "group": "Chany", "title": "Chany Image 9", "subtitle": "", "image": "pages/chany/9.webp", "desc": "" },
    { "group": "Chany", "title": "Chany Image 10", "subtitle": "", "image": "pages/chany/10.webp", "desc": "" },
    { "group": "Susi", "title": "Susi Image 1", "subtitle": "", "image": "pages/susi/1.webp", "desc": "" },
    { "group": "Susi", "title": "Susi Image 2", "subtitle": "", "image": "pages/susi/2.webp", "desc": "" },
    { "group": "Susi", "title": "Susi Image 3", "subtitle": "", "image": "pages/susi/3.webp", "desc": "" },
    { "group": "Susi", "title": "Susi Image 4", "subtitle": "", "image": "pages/susi/4.webp", "desc": "" },
    { "group": "Susi", "title": "Susi Image 5", "subtitle": "", "image": "pages/susi/5.webp", "desc": "", "qrCodes": [{ "url": "https://www.airbnb.jp/rooms/1265175676912399071?source_impression_id=p3_1772071518_P3_NmkBB2stzZRyK", "type": "link", "position": "bottom-center-right-aligned-1", "label": "寿司アートホテル airbnb" }, { "url": "https://www.booking.com/hotel/jp/sushi-art.html?aid=1725679&label=spot-lj0135268&chal_t=1772071515135&force_referer=https%3A%2F%2Fwww.google.com%2F", "type": "link", "position": "bottom-center-right-aligned-2", "label": "寿司アートホテル Booking.com" }] },
    { "group": "Susi", "title": "Susi Image 6", "subtitle": "", "image": "pages/susi/6.webp", "desc": "" },
    { "group": "Susi", "title": "Susi Image 7", "subtitle": "", "image": "pages/susi/7.webp", "desc": "" },
    { "group": "Susi", "title": "Susi Image 8", "subtitle": "", "image": "pages/susi/8.webp", "desc": "" },
    { "group": "Susi", "title": "Susi Image 9", "subtitle": "", "image": "pages/susi/9.webp", "desc": "" },
    { "group": "Susi", "title": "Susi Image 10", "subtitle": "", "image": "pages/susi/10.webp", "desc": "" },
    { "group": "Home", "title": "Home Image 1", "subtitle": "", "image": "pages/home/1.webp", "desc": "" },
    { "group": "Home", "title": "Home Image 2", "subtitle": "", "image": "pages/home/2.webp", "desc": "" },
    { "group": "Home", "title": "Home Image 3", "subtitle": "", "image": "pages/home/3.webp", "desc": "" },
    { "group": "Home", "title": "Home Image 4", "subtitle": "", "image": "pages/home/4.webp", "desc": "" },
    { "group": "Home", "title": "Home Image 5", "subtitle": "", "image": "pages/home/5.webp", "desc": "" },
    { "group": "Home", "title": "Home Image 6", "subtitle": "", "image": "pages/home/6.webp", "desc": "" },
    { "group": "Home", "title": "Home Image 7", "subtitle": "", "image": "pages/home/7.webp", "desc": "" },
    { "group": "Home", "title": "Home Image 8", "subtitle": "", "image": "pages/home/8.webp", "desc": "" },
    { "group": "Natto", "title": "Natto Image 1", "subtitle": "", "image": "pages/natto/1.webp", "desc": "" },
    { "group": "Natto", "title": "Natto Image 2", "subtitle": "", "image": "pages/natto/2.webp", "desc": "" },
    { "group": "Natto", "title": "Natto Image 3", "subtitle": "", "image": "pages/natto/3.webp", "desc": "" },
    { "group": "Natto", "title": "Natto Image 4", "subtitle": "", "image": "pages/natto/4.webp", "desc": "" },
    { "group": "Natto", "title": "Natto Image 5", "subtitle": "", "image": "pages/natto/5.webp", "desc": "" },
    { "group": "Natto", "title": "Natto Image 6", "subtitle": "", "image": "pages/natto/6.webp", "desc": "" },
    { "group": "Natto", "title": "Natto Image 7", "subtitle": "", "image": "pages/natto/7.webp", "desc": "" },
    { "group": "Natto", "title": "Natto Image 8", "subtitle": "", "image": "pages/natto/8.webp", "desc": "" },
    { "group": "Suihanki", "title": "Suihanki Image 1", "subtitle": "", "image": "pages/suihanki/1.webp", "desc": "" },
    { "group": "Suihanki", "title": "Suihanki Image 2", "subtitle": "", "image": "pages/suihanki/2.webp", "desc": "" },
    { "group": "Suihanki", "title": "Suihanki Image 3", "subtitle": "", "image": "pages/suihanki/3.webp", "desc": "" },
    { "group": "Suihanki", "title": "Suihanki Image 4", "subtitle": "", "image": "pages/suihanki/4.webp", "desc": "" },
    { "group": "Suihanki", "title": "Suihanki Image 5", "subtitle": "", "image": "pages/suihanki/5.webp", "desc": "" },
    { "group": "Suihanki", "title": "Suihanki Image 6", "subtitle": "", "image": "pages/suihanki/6.webp", "desc": "" },
    { "group": "Suihanki", "title": "Suihanki Image 7", "subtitle": "", "image": "pages/suihanki/7.webp", "desc": "" },
    { "group": "Suihanki", "title": "Suihanki Image 8", "subtitle": "", "image": "pages/suihanki/8.webp", "desc": "" },
    { "group": "Ac", "title": "Ac Image 1", "subtitle": "", "image": "pages/ac/1.webp", "desc": "" },
    { "group": "Ac", "title": "Ac Image 2", "subtitle": "", "image": "pages/ac/2.webp", "desc": "" },
    { "group": "Ac", "title": "Ac Image 3", "subtitle": "", "image": "pages/ac/3.webp", "desc": "" },
    { "group": "Ac", "title": "Ac Image 4", "subtitle": "", "image": "pages/ac/4.webp", "desc": "" },
    { "group": "Mikanten", "title": "Mikanten Image 1", "subtitle": "", "image": "pages/mikanten/1.webp", "desc": "" },
    { "group": "Mikanten", "title": "Mikanten Image 2", "subtitle": "", "image": "pages/mikanten/2.webp", "desc": "" },
    { "group": "Mikanten", "title": "Mikanten Image 3", "subtitle": "", "image": "pages/mikanten/3.webp", "desc": "" },
    { "group": "Mikanten", "title": "Mikanten Image 4", "subtitle": "", "image": "pages/mikanten/4.webp", "desc": "" },
    { "group": "Mikanten", "title": "Mikanten Image 5", "subtitle": "", "image": "pages/mikanten/5.webp", "desc": "" },
    { "group": "Mikanten", "title": "Mikanten Image 6", "subtitle": "", "image": "pages/mikanten/6.webp", "desc": "" },
    { "group": "Mikanten", "title": "Mikanten Image 7", "subtitle": "", "image": "pages/mikanten/7.webp", "desc": "" },
    { "group": "Mikanten", "title": "Mikanten Image 8", "subtitle": "", "image": "pages/mikanten/8.webp", "desc": "" },
    { "group": "Palette", "title": "Palette Image 1", "subtitle": "", "image": "pages/palette/1.webp", "desc": "" },
    { "group": "Palette", "title": "Palette Image 2", "subtitle": "", "image": "pages/palette/2.webp", "desc": "" },
    { "group": "Palette", "title": "Palette Image 3", "subtitle": "", "image": "pages/palette/3.webp", "desc": "" },
    { "group": "Palette", "title": "Palette Image 4", "subtitle": "", "image": "pages/palette/4.webp", "desc": "" },
    { "group": "Palette", "title": "Palette Image 5", "subtitle": "", "image": "pages/palette/5.webp", "desc": "", "qrCodes": [{ "url": "pages/palette/movie1.mp4", "type": "video", "position": "bottom-center-right-aligned-1", "label": "Movie1" }, { "url": "pages/palette/movie2.mp4", "type": "video", "position": "bottom-center-right-aligned-2", "label": "Movie2" }] },
    { "group": "Palette", "title": "Palette Image 6", "subtitle": "", "image": "pages/palette/6.webp", "desc": "" },
    { "group": "Kimono", "title": "Kimono Image 1", "subtitle": "", "image": "pages/kimono/1.webp", "desc": "" },
    { "group": "Kimono", "title": "Kimono Image 2", "subtitle": "", "image": "pages/kimono/2.webp", "desc": "" },
    { "group": "Kimono", "title": "Kimono Image 3", "subtitle": "", "image": "pages/kimono/3.webp", "desc": "" },
    { "group": "Kimono", "title": "Kimono Image 4", "subtitle": "", "image": "pages/kimono/4.webp", "desc": "" },
    { "group": "Kimono", "title": "Kimono Image 5", "subtitle": "", "image": "pages/kimono/5.webp", "desc": "" },
    { "group": "Kimono", "title": "Kimono Image 6", "subtitle": "", "image": "pages/kimono/6.webp", "desc": "" },
    { "group": "End", "title": "Blank", "image": "pages/title/title1.webp", "isExtra": true, "isBlank": true },
    { "group": "End", "title": "Reset", "image": "pages/title/title1.webp", "isExtra": true, "isReset": true }
];




// ==========================================
// Global Variables
// ==========================================
let pageFlip;
const ASPECT_RATIO = 1.414; // A3 Landscape aspect ratio

// DOM Elements
const views = {
    flip: document.getElementById('view-flip'),
    scroll: document.getElementById('view-scroll'),
    grid: document.getElementById('view-grid'),
    movie: document.getElementById('view-movie')
};

const btns = {
    flip: document.getElementById('btn-flip'),
    scroll: document.getElementById('btn-scroll'),
    grid: document.getElementById('btn-grid'),
    movie: document.getElementById('btn-movie'),
    fullscreen: document.getElementById('btn-fullscreen')
};

// ==========================================
// Initialization
// ==========================================
document.addEventListener('DOMContentLoaded', () => {
    generateDOM();
    initPageFlip();
    setupEventListeners();
    switchView('flip');

    // Auto-appear animation for scroll view on load if it were active
    // setupScrollObserver();
});

// ==========================================
// DOM Generation
// ==========================================
function generateDOM() {
    const flipBook = document.getElementById('flip-book');
    const scrollContainer = document.getElementById('scroll-container');
    const gridContainer = document.getElementById('grid-container');
    const movieContainer = document.getElementById('movie-container');

    // 1. Initialize buffers
    let flipHTML = '';
    let navHTML = '<img src="logo/title.png" class="nav-title-logo" alt="Title Logo">';
    const groupStartPages = {};
    const movieGroups = {};

    // --- Process all items for different views ---
    portfolioData.forEach((item, index) => {
        // A. Flip Mode Pages
        const sideClass = index % 2 === 0 ? 'page-right' : 'page-left';
        let qrOverlay = '';
        if (item.qrCodes && item.qrCodes.length > 0) {
            item.qrCodes.forEach(qr => {
                let qrImgSrc = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(qr.url)}`;
                let action = qr.type === 'video' ? `onclick="openVideoModal('${qr.url}'); event.stopPropagation();" onmousedown="event.stopPropagation();" ontouchstart="event.stopPropagation();"` : `onclick="window.open('${qr.url}', '_blank'); event.stopPropagation();" onmousedown="event.stopPropagation();" ontouchstart="event.stopPropagation();"`;
                qrOverlay += `<div class="qr-button qr-${qr.position}" ${action}><img src="${qrImgSrc}"></div>`;
            });
        }
        if (item.isBlank) {
            flipHTML += `
                <div class="page ${sideClass}">
                    <div class="page-content" style="background: #fff;"></div>
                </div>`;
        } else if (item.isReset) {
            flipHTML += `
                <div class="page ${sideClass}">
                    <div class="page-content" style="background: #fff; display: flex; align-items: center; justify-content: center; cursor: pointer;" onclick="flipBackToStart();">
                        <img src="logo/title.png" style="width: 50%; height: auto; object-fit: contain;">
                    </div>
                </div>`;
        } else {
            flipHTML += `
                <div class="page ${sideClass}">
                    <div class="page-content" style="position: relative;">
                        <img src="${item.image}" class="page-image-full" loading="lazy">
                        ${qrOverlay}
                    </div>
                </div>`;
        }

        // B. Top Nav Gathering
        if (item.group && !groupStartPages[item.group]) {
            groupStartPages[item.group] = index;
            // Determine nav content: Text for Title, Image logo for others (1-12)
            const groupNames = ["Passpeople", "Jagda", "Ieicon", "Chany", "Susi", "Home", "Natto", "Suihanki", "Ac", "Mikanten", "Palette", "Kimono"];
            let navContent = item.group;
            let groupIndex = groupNames.indexOf(item.group);
            if (groupIndex !== -1) {
                navContent = `<img src="logo/${groupIndex + 1}.png" class="nav-logo-img" alt="${item.group}">`;
            }

            // Remove TITLE button entirely from top UI
            if (item.group !== "Title") {
                navHTML += `<button class="nav-link" onclick="goToProject('${item.group}', ${index})">${navContent}</button>`;
            }
        }



        // D. Aggregating Movie Data
        if (item.qrCodes || item.type === "video") {
            if (!movieGroups[item.group]) movieGroups[item.group] = [];
            if (item.qrCodes) {
                item.qrCodes.forEach(q => movieGroups[item.group].push({ ...q, title: item.title, thumbnail: item.image }));
            } else if (item.type === "video") {
                movieGroups[item.group].push({ url: item.videoUrl, type: "video", title: item.title, thumbnail: item.image });
            }
        }
    });

    // C & E. Generate Staggered Spreads for Grid and Scroll
    // First spread has only a right page (index 0). Subsequent have two pages.
    // Filter out extra pages (reset/blank) for Grid and Scroll views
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
    }

    let gridHTML = '';
    let scrollHTML = '';
    let currentGridGroup = null;

    spreads.forEach(spread => {
        let groupForSpread = spread.left && spread.left.item.group ? spread.left.item.group
            : (spread.right && spread.right.item.group ? spread.right.item.group : null);

        if (groupForSpread && groupForSpread !== currentGridGroup) {
            currentGridGroup = groupForSpread;
            const groupNames = ["Passpeople", "Jagda", "Ieicon", "Chany", "Susi", "Home", "Natto", "Suihanki", "Ac", "Mikanten", "Palette", "Kimono"];
            let headerContent = currentGridGroup;
            let groupIndex = groupNames.indexOf(currentGridGroup);
            if (groupIndex !== -1) {
                headerContent = `<img src="logo/${groupIndex + 1}.png" class="section-logo-img" alt="${currentGridGroup}">`;
            } else if (currentGridGroup === "Title" || currentGridGroup === "End") {
                headerContent = `<img src="logo/title.png" class="section-logo-img" alt="Title">`; // Insert title.png instead of blank text
            }

            if (headerContent !== "") {
                gridHTML += `<div class="grid-group-header"><h2>${headerContent}</h2></div>`;
                scrollHTML += `<div class="scroll-group-header"><h2>${headerContent}</h2></div>`;
            }
        }

        const createMiniPage = (pageData) => {
            if (!pageData) return '<div class="mini-page empty-page" style="background: transparent; border: none;"></div>';
            const item = pageData.item;

            if (item.isBlank) {
                return `<div class="mini-page blank-page" style="background: #fff; border: none;"></div>`;
            }

            if (item.isReset) {
                return `
                    <div class="mini-page reset-page" onclick="flipBackToStart(); event.stopPropagation();" style="background: #fff; display: flex; align-items: center; justify-content: center; cursor: pointer;">
                        <img src="logo/title.png" class="last-page-logo" style="width: 60%; height: auto; object-fit: contain;">
                    </div>`;
            }

            let qrOverlay = '';
            if (item.qrCodes && item.qrCodes.length > 0) {
                item.qrCodes.forEach(qr => {
                    let qrImgSrc = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(qr.url)}`;
                    let action = qr.type === 'video' ? `onclick="openVideoModal('${qr.url}'); event.stopPropagation();" onmousedown="event.stopPropagation();" ontouchstart="event.stopPropagation();"` : `onclick="window.open('${qr.url}', '_blank'); event.stopPropagation();" onmousedown="event.stopPropagation();" ontouchstart="event.stopPropagation();"`;
                    qrOverlay += `<div class="qr-button qr-${qr.position}" ${action}><img src="${qrImgSrc}"></div>`;
                });
            }
            return `<div class="mini-page"><img src="${item.image}" loading="lazy">${qrOverlay}</div>`;
        };

        const leftHTML = createMiniPage(spread.left);
        const rightHTML = createMiniPage(spread.right);
        const targetIndex = spread.left ? spread.left.index : spread.right.index;

        gridHTML += `
            <div class="grid-spread" onclick="goToProject('', ${targetIndex})">
                ${leftHTML}
                ${rightHTML}
            </div>
        `;

        scrollHTML += `
            <article class="scroll-spread" onclick="goToProject('', ${targetIndex})">
                ${leftHTML}
                ${rightHTML}
            </article>
        `;
    });

    gridContainer.innerHTML = gridHTML;
    scrollContainer.innerHTML = scrollHTML;

    // F. Generate Consolidated Movie View
    let finalMovieHTML = '';
    for (const [group, items] of Object.entries(movieGroups)) {
        finalMovieHTML += `
            <div class="movie-group">
                <h3>${(() => {
                const groupNames = ["Passpeople", "Jagda", "Ieicon", "Chany", "Susi", "Home", "Natto", "Suihanki", "Ac", "Mikanten", "Palette", "Kimono"];
                let groupIndex = groupNames.indexOf(group);
                if (groupIndex !== -1) {
                    return `<img src="logo/${groupIndex + 1}.png" class="section-logo-img" alt="${group}">`;
                }
                return group;
            })()}</h3>
                <div class="movie-grid">
                    ${items.map(m => {
                let icon = m.type === 'video' ? 'fa-play' : 'fa-link';
                let action = m.type === 'video' ? `openVideoModal('${m.url}')` : `window.open('${m.url}', '_blank')`;
                let qrImgStr = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(m.url)}`;
                const displayTitle = m.label || m.title;
                return `
                            <div class="movie-card" onclick="${action}; event.stopPropagation();" onmousedown="event.stopPropagation();" ontouchstart="event.stopPropagation();">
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
                        `;
            }).join('')}
                </div>
            </div>
        `;
    }
    movieContainer.innerHTML = finalMovieHTML;

    // G. Finalize Flip Book and Nav
    flipBook.innerHTML = flipHTML;
    const topNav = document.getElementById('top-nav');
    if (topNav) topNav.innerHTML = navHTML;
}

function initPageFlip() {
    const flipContainer = document.getElementById('flip-container');
    const flipBookEl = document.getElementById('flip-book');

    // Calculates dimensions based on container and aspect ratio
    const containerWidth = flipContainer.clientWidth * 0.9;
    const containerHeight = flipContainer.clientHeight * 0.9;

    // We need to fit two pages side-by-side. 
    // User requested EACH PAGE to be A3 Landscape (1.414 : 1).
    // Therefore, Page Width : Page Height = 1.414 : 1

    // Determine bounds
    let pageHeight = containerHeight;
    let pageWidth = pageHeight * 1.414;

    // Check if it fits width-wise (both pages)
    if ((pageWidth * 2) > containerWidth) {
        pageWidth = containerWidth / 2;
        pageHeight = pageWidth / 1.414;
    }

    try {
        pageFlip = new St.PageFlip(flipBookEl, {
            width: pageWidth,
            height: pageHeight,
            size: "fixed",
            minWidth: 300,
            maxWidth: 2000,
            minHeight: 200,
            maxHeight: 1500,
            maxShadowOpacity: 0.6,
            showCover: true,
            usePortrait: false, // Force 2-page spread
            mobileScrollSupport: false,
            flippingTime: 400 // Faster flip
        });

        pageFlip.loadFromHTML(document.querySelectorAll('.page'));

        // Update pagination
        document.getElementById('flip-page-total').textContent = pageFlip.getPageCount();

        pageFlip.on('flip', (e) => {
            document.getElementById('flip-page-current').textContent = e.data + 1;
        });

    } catch (error) {
        console.error("PageFlip initialization error:", error);
    }
}

// ==========================================
// Event Listeners & Interactions
// ==========================================
function setupEventListeners() {
    // Mode Switching
    btns.flip.addEventListener('click', () => switchView('flip'));
    btns.scroll.addEventListener('click', () => {
        switchView('scroll');
        // Trigger scroll animations manually since intersection observer might miss them initially
        setTimeout(() => {
            const items = document.querySelectorAll('.scroll-item');
            items.forEach((item, index) => {
                setTimeout(() => item.classList.add('visible'), index * 150);
            });
        }, 100);
    });
    btns.grid.addEventListener('click', () => switchView('grid'));
    btns.movie.addEventListener('click', () => switchView('movie'));

    // Pagination Controls
    const btnPrev = document.getElementById('btn-prev-page');
    const btnNext = document.getElementById('btn-next-page');

    if (btnPrev && btnNext) {
        btnPrev.addEventListener('click', () => {
            if (pageFlip) pageFlip.flipPrev();
        });
        btnNext.addEventListener('click', () => {
            if (pageFlip) pageFlip.flipNext();
        });
    }

    // Fullscreen Toggle
    btns.fullscreen.addEventListener('click', toggleFullscreen);

    // Grid Item Click -> Go to Flip Mode at specific page
    document.querySelectorAll('.grid-item').forEach(item => {
        item.addEventListener('click', () => {
            const targetPage = parseInt(item.getAttribute('data-page-index'), 10);
            switchView('flip');
            if (pageFlip) {
                setTimeout(() => {
                    pageFlip.turnToPage(targetPage);
                }, 400); // Wait for transition
            }
        });
    });

    // Window Resize -> Recalculate PageFlip (Skip if Fullscreen)
    let resizeTimer;
    window.addEventListener('resize', () => {
        // Prevent reload if we are toggling fullscreen
        if (document.fullscreenElement || document.webkitFullscreenElement || document.mozFullScreenElement || document.msFullscreenElement) {
            return;
        }

        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(() => {
            if (views.flip.classList.contains('active')) {
                // In production, calling pageFlip.update() is better, but reloading works for robust resizing here.
                location.reload();
            }
        }, 400); // Debounce longer
    });

    // Intersection Observer for Scroll effect
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll('.scroll-item').forEach(item => {
        observer.observe(item);
    });
}

function switchView(targetView) {
    // Hide all
    Object.values(views).forEach(v => v.classList.remove('active'));
    Object.values(btns).forEach(b => {
        if (b.id !== 'btn-fullscreen') b.classList.remove('active');
    });

    // Show target
    views[targetView].classList.add('active');
    btns[targetView].classList.add('active');

    // Control top-nav visibility: ONLY show in 'flip' mode
    const topNav = document.getElementById('top-nav');
    if (topNav) {
        if (targetView === 'flip') {
            topNav.style.display = 'flex';
        } else {
            topNav.style.display = 'none';
        }
    }
}

function toggleFullscreen() {
    if (!document.fullscreenElement && !document.mozFullScreenElement && !document.webkitFullscreenElement && !document.msFullscreenElement) {
        const elem = document.documentElement;
        if (elem.requestFullscreen) {
            elem.requestFullscreen();
        } else if (elem.webkitRequestFullscreen) { /* Safari */
            elem.webkitRequestFullscreen();
        } else if (elem.msRequestFullscreen) { /* IE11 */
            elem.msRequestFullscreen();
        } else if (elem.mozRequestFullScreen) { /* Firefox */
            elem.mozRequestFullScreen();
        }
        btns.fullscreen.innerHTML = '<i class="fa-solid fa-compress"></i>';
    } else {
        if (document.exitFullscreen) {
            document.exitFullscreen();
        } else if (document.webkitExitFullscreen) { /* Safari */
            document.webkitExitFullscreen();
        } else if (document.msExitFullscreen) { /* IE11 */
            document.msExitFullscreen();
        } else if (document.mozCancelFullScreen) { /* Firefox */
            document.mozCancelFullScreen();
        }
        btns.fullscreen.innerHTML = '<i class="fa-solid fa-expand"></i>';
    }
}

// ==========================================
// Video Modal Logic
// ==========================================
function openVideoModal(videoUrl) {
    const modal = document.getElementById('video-modal');
    const video = document.getElementById('fullscreen-video');
    video.src = videoUrl;
    modal.classList.remove('modal-hidden');
    video.play();
}

function closeVideoModal() {
    const modal = document.getElementById('video-modal');
    const video = document.getElementById('fullscreen-video');
    video.pause();
    video.src = "";
    modal.classList.add('modal-hidden');
}

document.addEventListener('DOMContentLoaded', () => {
    const closeBtn = document.getElementById('btn-close-video');
    if (closeBtn) {
        closeBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            closeVideoModal();
        });
    }

    // 背景をクリックした時にも閉じる
    const modal = document.getElementById('video-modal');
    if (modal) {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                closeVideoModal();
            }
        });
    }
});

function goToProject(groupName, pageIndex) {
    switchView('flip');
    if (pageFlip) {
        setTimeout(() => {
            pageFlip.turnToPage(pageIndex);
        }, 100);
    }
}

function flipBackToStart() {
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

    // Sample images from portfolioData, excluding extras
    const imagePool = portfolioData.filter(item => !item.isExtra && item.image).map(item => item.image);

    const leafCount = 12;
    const pageW = rect.width / 2;
    const pageH = rect.height;

    // Total duration ~2s
    const stagger = 0.1;
    const startDelay = 0.3; // Delay the start of leaves slightly

    for (let i = 0; i < leafCount; i++) {
        const leaf = document.createElement('div');
        leaf.className = 'reset-leaf';

        leaf.style.width = `${pageW}px`;
        leaf.style.height = `${pageH}px`;
        leaf.style.top = `${rect.top}px`;
        leaf.style.left = `${rect.left}px`;

        const randomImg = imagePool[Math.floor(Math.random() * imagePool.length)];
        leaf.innerHTML = `<img src="${randomImg}" style="width: 100%; height: 100%; object-fit: cover;">`;

        // Use the startDelay
        leaf.style.animation = `fake-flip-reverse 0.8s ease-in-out ${startDelay + (i * stagger)}s forwards`;
        overlay.appendChild(leaf);
    }

    // DELAY the book disappearance so it starts after leaves are already flipping
    setTimeout(() => {
        flipBook.classList.add('book-resetting');
    }, 500);

    setTimeout(() => {
        pageFlip.turnToPage(0);
        flipBook.classList.remove('book-resetting');
    }, 1500); // Reset after most leaves covered the surface

    setTimeout(() => {
        overlay.style.display = 'none';
        overlay.innerHTML = '';
    }, 2500);
}
