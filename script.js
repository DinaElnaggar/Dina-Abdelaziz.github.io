const $ = (s, root = document) => root.querySelector(s);
const $$ = (s, root = document) => [...root.querySelectorAll(s)];

/* ---------- Mobile menu ---------- */
const navToggle = $('[data-nav-toggle]');
const navMenu = $('[data-nav-menu]');
const navLinks = $$('.nav-link');
function setMenu(open) {
    navToggle.setAttribute('aria-expanded', String(open));
    navToggle.textContent = open ? 'Close' : 'Menu';
    navMenu.classList.toggle('is-open', open);
}
navToggle.addEventListener('click', () => setMenu(!navMenu.classList.contains('is-open')));
navLinks.forEach((link) => link.addEventListener('click', () => setMenu(false)));
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setMenu(false); });

/* ---------- Active nav link ---------- */
const sections = $$('main section[id]');
function onScroll() {
    const active = sections.filter((s) => s.getBoundingClientRect().top <= 160).pop();
    navLinks.forEach((l) => l.classList.toggle('active', !!active && l.hash === `#${active.id}`));
}
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

/* ---------- Theme toggle ---------- */
$('[data-theme-toggle]').addEventListener('click', () => {
    const next = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
    document.documentElement.dataset.theme = next;
    $('meta[name="theme-color"]').setAttribute('content', next === 'light' ? '#ffffff' : '#111111');
    try { localStorage.setItem('theme', next); } catch (e) { /* storage blocked: theme just won't persist */ }
});

/* ---------- Project filter ---------- */
const filterBtns = $$('[data-filter]');
const projectRows = $$('[data-cat]');
filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
        const f = btn.dataset.filter;
        filterBtns.forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
        projectRows.forEach((row) => { row.hidden = f !== 'all' && !row.dataset.cat.split(' ').includes(f); });
    });
});

/* ---------- Copy email ---------- */
const copyBtn = $('[data-copy]');
copyBtn.addEventListener('click', async () => {
    const label = $('span', copyBtn);
    try {
        await navigator.clipboard.writeText(copyBtn.dataset.copy);
        label.textContent = 'Copied!';
    } catch (e) {
        label.textContent = copyBtn.dataset.copy;
    }
    setTimeout(() => { label.textContent = 'Copy email'; }, 2000);
});
