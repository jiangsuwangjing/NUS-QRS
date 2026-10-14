const NAV_LINKS = [
    ['about/', 'About'],
    ['projects/', 'Projects'],
    ['programmes/', 'Programmes'],
    ['events/', 'Events'],
    ['publications/', 'Publications'],
    ['join_us/', 'Join Us']
];

const root = document.body.dataset.root || '';

function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, character => ({
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#39;'
    }[character]));
}

function renderHeader() {
    const header = document.getElementById('header');
    if (!header) return;
    const links = NAV_LINKS.map(([href, label]) =>
        `<a href="${root}${href}" class="${href === 'join_us/' ? 'nav-cta' : 'nav-link'}">${label}</a>`
    ).join('');
    header.innerHTML = `
        <nav class="qrs-header-nav container mx-auto px-6 py-4 flex justify-between items-center flex-wrap">
            <a href="${root}" class="qrs-brand flex items-center gap-3">
                <img src="${root}assets/logo.png" alt="" class="qrs-wordmark">
                <span class="qrs-brand-title">QRS@NUS</span>
            </a>
            <button id="mobile-menu-button" class="md:hidden p-2 rounded-md hover:bg-white/10"
                    aria-label="Toggle navigation menu" aria-expanded="false" aria-controls="mobile-menu">☰</button>
            <div id="mobile-menu" class="hidden md:flex w-full md:w-auto items-center mt-4 md:mt-0">
                <div class="flex flex-col md:flex-row md:items-center w-full space-y-3 md:space-y-0 md:space-x-4 lg:space-x-5 text-sm">${links}</div>
            </div>
        </nav>`;
}

function renderFooter() {
    const footer = document.getElementById('site-footer');
    if (!footer) return;
    const year = new Date().getFullYear();
    footer.innerHTML = `
        <div class="container mx-auto px-6 py-10">
            <div class="footer-columns">
                <div class="footer-col footer-col-brand">
                    <div class="footer-brand">
                        <img src="${root}assets/logo.png" alt="" class="qrs-footer-wordmark">
                        <span class="footer-brand-name">QRS@NUS</span>
                    </div>
                    <p class="footer-blurb">A student-led NUS community for quantitative research and technical learning.</p>
                </div>
                <div class="footer-col">
                    <h4 class="footer-col-title">Explore</h4>
                    <nav class="footer-links">${NAV_LINKS.map(([href, label]) => `<a href="${root}${href}" class="footer-link">${label}</a>`).join('')}</nav>
                </div>
            </div>
            <div class="footer-bottom">
                <p><a href="${root}contact/" class="font-medium">Contact QRS@NUS</a></p>
                <p class="footer-copyright">&copy; ${year} NUS Quantitative Research Society.</p>
            </div>
        </div>`;
}

function setupInteractions() {
    const button = document.getElementById('mobile-menu-button');
    const menu = document.getElementById('mobile-menu');
    if (button && menu) {
        button.addEventListener('click', () => {
            const open = !menu.classList.contains('hidden');
            menu.classList.toggle('hidden');
            button.setAttribute('aria-expanded', String(!open));
        });
    }
    document.querySelectorAll('.nav-link, .nav-cta').forEach(link => {
        if (new URL(link.href).pathname === window.location.pathname) {
            link.classList.add('nav-link-active');
            link.setAttribute('aria-current', 'page');
        }
    });
}

async function loadData(name) {
    const response = await fetch(`${root}data/${name}.json`, { cache: 'no-cache' });
    if (!response.ok) throw new Error(`Unable to load ${name}.json (${response.status})`);
    return response.json();
}

function emptyState(message) {
    return `<div class="empty-state"><h3 class="card-title">Content coming soon</h3><p>${escapeHtml(message)}</p></div>`;
}

function renderCollection() {
    const collection = document.querySelector('[data-collection]');
    if (!collection) return;
    const type = collection.dataset.collection;
    loadData(type).then(items => {
        if (!items.length) {
            collection.innerHTML = emptyState(collection.dataset.empty || 'No public entries have been added yet.');
            return;
        }
        collection.innerHTML = items.map(item => `
            <article class="home-card">
                <h2 class="card-title">${escapeHtml(item.title)}</h2>
                <p class="card-description">${escapeHtml(item.summary || item.description || '')}</p>
                ${item.venue || item.year ? `<p class="publication-meta">${escapeHtml(item.venue || '')}${item.venue && item.year ? ' · ' : ''}${escapeHtml(item.year || '')}</p>` : ''}
                ${item.url ? `<p><a class="card-link" href="${escapeHtml(item.url)}" target="_blank" rel="noopener noreferrer">[Open publication]</a></p>` : ''}
            </article>`).join('');
    }).catch(error => {
        console.error(error);
        collection.innerHTML = emptyState('This section is temporarily unavailable.');
    });
}

document.addEventListener('DOMContentLoaded', () => {
    renderHeader();
    renderFooter();
    setupInteractions();
    renderCollection();
});
