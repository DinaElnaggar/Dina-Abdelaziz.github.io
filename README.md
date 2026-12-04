# Dina Abdelaziz Elnaggar - Portfolio

Static GitHub Pages portfolio for Dina Abdelaziz Elnaggar, positioned around squad leadership, full stack engineering, AI-assisted development, secure APIs, ERP platforms, healthcare software, marketplace systems, AWS integrations, Stripe, and production support.

## Features

- Static HTML, CSS, and JavaScript with no build step
- Squad lead / full stack hero, profile, experience, systems, skills, education, and contact sections
- Downloadable CV asset in `assets/Dina-Abdelaziz-Elnaggar-CV.pdf`
- Responsive navigation and mobile-friendly layout
- Lightweight scroll reveal, active navigation state, and back-to-top interaction

## Structure

```text
.
├── assets/
│   └── Dina-Abdelaziz-Elnaggar-CV.pdf
├── favicon.svg
├── index.html
├── script.js
├── site.webmanifest
└── styles.css
```

## Updating the CV

The CV PDF is generated from `scripts/build_cv.py` (needs `reportlab`):

```bash
python3 scripts/build_cv.py
```

## Local Preview

Run a static server from the project root:

```bash
python3 -m http.server 4173
```

Then open `http://localhost:4173`.

## Contact

- Email: `dinaabdelaziz514@gmail.com`
- Phone: `+201000319900`
- LinkedIn: <https://www.linkedin.com/in/dina-elnaggar-77d>
- GitHub: <https://github.com/DinaElnaggar>
