# Sameeul Khondoker Jisan: portfolio

[![Site check](https://github.com/SameeulKhondokerJisan/my-portfolio/actions/workflows/ci.yml/badge.svg)](https://github.com/SameeulKhondokerJisan/my-portfolio/actions/workflows/ci.yml)

Personal portfolio of Sameeul Khondoker Jisan: data analytics, business intelligence and data science. Data Science Intern at Codio AI Solution; B.Sc. in Software Engineering (Major in Data Science), Daffodil International University; six IBM Professional Certificates. SQL, Excel, Power BI, Tableau and Python.

Live site: https://sameeulkhondokerjisan.github.io/my-portfolio/

## Tech stack

A hand-built static site with no framework and no build step, deployed straight to GitHub Pages:

| Layer | Technology |
|-------|------------|
| Markup | HTML5 (semantic) |
| Styling | CSS3: design tokens (custom properties), grid, flexbox, light and dark themes, mobile-first breakpoints |
| Behaviour | Vanilla JavaScript (ES6): theme toggle, mobile menu, scroll reveals, KPI counters, project filters, copy to clipboard, contact form |
| Fonts | Google Fonts (Bricolage Grotesque, Inter, IBM Plex Mono) |
| Hosting | GitHub Pages |

## Project structure

```
.
├── index.html          # page structure and content (markup only)
├── css/
│   └── styles.css      # all styling (design tokens, layout, components, light/dark)
├── js/
│   └── main.js         # all interactivity (theme, nav, reveals, counters, project filters, clipboard, contact form)
├── img/
│   └── projects/       # 960x540 WebP previews of each case study's Power BI or Tableau dashboard
├── resume/
│   ├── README.md       # where the resume PDF comes from
│   └── Sameeul_Khondoker_Jisan_Data_Analyst_Resume.tex   # LaTeX source of the current resume
├── Sameeul_Khondoker_Jisan_Resume.pdf       # current resume (built from that source), served by the Download Resume button
├── icons/
│   ├── favicon-32.png, favicon-192.png, icon-512.png, apple-touch-icon.png   # browser-tab and home-screen icons
│   └── logo-body.png, logo-bar.png   # J logo split into two masks, recoloured per theme in CSS
├── jisan_portfolio.png  # 1200x630 social share card (Open Graph / Twitter)
├── Profile pic.png
├── jisan-logo.png       # original logo artwork (source for the icons)
├── 404.html             # "page not found" page (GitHub Pages serves it for any missing path)
├── site.webmanifest     # home-screen name and icons for Android
├── robots.txt
├── sitemap.xml
└── .github/
    ├── scripts/check_site.py   # link, anchor, manifest and sitemap check
    ├── workflows/ci.yml        # runs that check on every push and pull request
    └── dependabot.yml          # keeps the workflow's actions up to date
```

A small theme-detection script stays inline in `<head>` on purpose: it sets light or dark mode before first paint, so the page never flashes the wrong theme. All other logic lives in `js/main.js`.

## Features

- Light and dark themes with OS-preference detection and a manual toggle (saved in `localStorage`)
- Responsive layout, checked from 320px phones up to 1920px desktops, with no sideways scroll
- Resume download through plain `download` links, so they work without JavaScript
- Working contact form: messages are relayed to my Gmail inbox by [FormSubmit](https://formsubmit.co) (no API key, no account), with a pre-filled Gmail compose link as the fallback. One-time setup: submit the form once after deploying and click the confirmation email FormSubmit sends.
- Sections: Hero (analyst snapshot), About, Projects, Experience and Education, Skills, Certifications and Activities, Contact
- Projects: six case studies with dashboard previews and the data, method and result of each, filterable by tool (Power BI, Tableau) and method (causal inference, machine learning), plus four smaller projects. The Power BI previews are Python renderings of the report pages; the `.pbip` files are in each project repository.
- Verified content: facts come from the two-page Data Analyst resume (`Sameeul_Khondoker_Jisan_Resume.pdf`), the project repositories' READMEs and the Coursera certificates (each card links to its verification page). Update them together.
- Accessible, keyboard-navigable, reduced-motion friendly

## Local development

No build step. Open `index.html` directly, or serve the folder:

```bash
python3 -m http.server 8000   # then visit http://localhost:8000
```

## Checks

`python3 .github/scripts/check_site.py` checks that every local file the two pages link to exists, that every `#anchor` matches an element id, and that `site.webmanifest` and `sitemap.xml` parse. GitHub Actions runs it on every push and pull request.

© Sameeul Khondoker Jisan, Dhaka, Bangladesh
