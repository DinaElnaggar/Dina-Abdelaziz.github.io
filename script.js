const $ = (s, root = document) => root.querySelector(s);
const $$ = (s, root = document) => [...root.querySelectorAll(s)];
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

const header = $('[data-header]');
const navToggle = $('[data-nav-toggle]');
const navMenu = $('[data-nav-menu]');
const navLinks = $$('.nav-link');
const sections = $$('main section[id]');
const backToTop = $('[data-back-to-top]');
const progress = $('[data-progress]');
const glow = $('[data-glow]');

/* ---------- Mobile menu ---------- */
function setMenu(open) {
    navToggle.classList.toggle('is-active', open);
    navToggle.setAttribute('aria-expanded', String(open));
    navToggle.setAttribute('aria-label', open ? 'Close navigation menu' : 'Open navigation menu');
    navMenu.classList.toggle('is-open', open);
    document.body.classList.toggle('nav-open', open);
}
navToggle.addEventListener('click', () => setMenu(!navMenu.classList.contains('is-open')));
navLinks.forEach((link) => link.addEventListener('click', () => setMenu(false)));
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setMenu(false); });

/* ---------- Scroll: header, progress bar, active link ---------- */
function onScroll() {
    const y = window.scrollY;
    const max = document.documentElement.scrollHeight - window.innerHeight;
    header.classList.toggle('is-scrolled', y > 24);
    backToTop.classList.toggle('is-visible', y > 600);
    progress.style.setProperty('--progress', max > 0 ? y / max : 0);

    const active = sections.filter((s) => y >= s.offsetTop - 160).pop();
    navLinks.forEach((l) => l.classList.toggle('active', !!active && l.hash === `#${active.id}`));
}
window.addEventListener('scroll', onScroll, { passive: true });
backToTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' }));
onScroll();

/* ---------- Reveal on scroll (staggered per parent) ---------- */
const revealItems = $$('.reveal');
revealItems.forEach((el) => {
    const siblings = [...el.parentElement.children].filter((c) => c.classList.contains('reveal'));
    el.style.setProperty('--d', `${Math.min(siblings.indexOf(el), 6) * 80}ms`);
});
if ('IntersectionObserver' in window && !reduceMotion) {
    const io = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            entry.target.classList.add('is-visible');
            io.unobserve(entry.target);
        });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    revealItems.forEach((el) => io.observe(el));
} else {
    revealItems.forEach((el) => el.classList.add('is-visible'));
}

/* ---------- Typed roles ---------- */
const typedEl = $('[data-typed]');
const roles = ['Squad Lead', 'Full Stack Engineer', 'Laravel & Node.js developer', 'Next.js builder', 'AI-assisted engineer'];
if (typedEl && !reduceMotion) {
    let r = 0;
    let i = roles[0].length;
    let deleting = true;
    const tick = () => {
        const word = roles[r];
        i += deleting ? -1 : 1;
        typedEl.textContent = word.slice(0, i);
        let delay = deleting ? 40 : 75;
        if (!deleting && i === word.length) { deleting = true; delay = 1800; }
        else if (deleting && i === 0) { deleting = false; r = (r + 1) % roles.length; delay = 300; }
        setTimeout(tick, delay);
    };
    setTimeout(tick, 2200);
}

/* ---------- Count-up metrics ---------- */
const counters = $$('[data-count]');
if ('IntersectionObserver' in window && !reduceMotion) {
    const countIO = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            const el = entry.target;
            const target = Number(el.dataset.count);
            const start = performance.now();
            const step = (now) => {
                const t = Math.min((now - start) / 1200, 1);
                el.textContent = Math.round(target * (1 - Math.pow(1 - t, 3)));
                if (t < 1) requestAnimationFrame(step);
            };
            requestAnimationFrame(step);
            countIO.unobserve(el);
        });
    }, { threshold: 0.6 });
    counters.forEach((el) => { el.textContent = '0'; countIO.observe(el); });
}

/* ---------- Cursor spotlight on cards + background glow ---------- */
if (window.matchMedia('(hover: hover)').matches) {
    $$('.spot').forEach((card) => {
        card.addEventListener('pointermove', (e) => {
            const r = card.getBoundingClientRect();
            card.style.setProperty('--mx', `${e.clientX - r.left}px`);
            card.style.setProperty('--my', `${e.clientY - r.top}px`);
        });
    });
    if (!reduceMotion) {
        window.addEventListener('pointermove', (e) => {
            glow.style.setProperty('--gx', `${e.clientX}px`);
            glow.style.setProperty('--gy', `${e.clientY}px`);
        }, { passive: true });
    }
}

/* ---------- Theme toggle ---------- */
$('[data-theme-toggle]').addEventListener('click', () => {
    const next = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
    document.documentElement.dataset.theme = next;
    $('meta[name="theme-color"]').setAttribute('content', next === 'light' ? '#fffaf3' : '#0b0d14');
    try { localStorage.setItem('theme', next); } catch (e) { /* storage blocked: theme just won't persist */ }
});

/* ---------- Project filter ---------- */
const filterBtns = $$('[data-filter]');
const projectCards = $$('.project-card');
filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
        const f = btn.dataset.filter;
        filterBtns.forEach((b) => {
            b.classList.toggle('is-active', b === btn);
            b.setAttribute('aria-pressed', String(b === btn));
        });
        projectCards.forEach((card) => {
            const show = f === 'all' || card.dataset.cat.split(' ').includes(f);
            card.hidden = !show;
            card.classList.remove('is-filtered-in');
            if (show) { void card.offsetWidth; card.classList.add('is-filtered-in', 'is-visible'); }
        });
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
