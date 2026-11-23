# MAXSPACE | Creative Technology Studio (Clone)

A complete clone of [https://maxspace-mu.vercel.app/](https://maxspace-mu.vercel.app/).

## Overview

- **Framework**: React SPA (Single Page Application)
- **Styling**: Tailwind CSS & Space Grotesk / JetBrains Mono typography
- **Theme**: Dark / Futuristic Creative Technology aesthetic
- **Assets**: 100+ code chunks, icons, fonts, stylesheets, and local media assets in `assets/`

## Available Routes

- `/` — Homepage (Hero, Stats, Featured Services, Platforms, Process, Portfolio, Blog, Contact)
- `/services` — Creative technology services
- `/projects` — Project showcase & case studies
- `/project/:id` — Individual project details
- `/process` — Methodology & workflow
- `/business` — Enterprise & business solutions
- `/platforms` — Platform engineering overview
- `/platform/video-streaming` — Video streaming showcase
- `/platform/music-streaming` — Music streaming showcase
- `/platform/content-creator` — Content creator platform showcase
- `/platform/events-management` — Events management showcase
- `/platform/business-directory` — Business directory showcase
- `/platform/interior-renovation-projects` — Renovation & space projects
- `/platform/corporate-intranet` — Corporate intranet showcase
- `/blog` — Tech insights and articles
- `/blog/:slug` — Individual blog article
- `/contact` — Contact form & consultation request
- `/chat` — Interactive studio assistant
- `/portfolio-advisor` — Project & budget estimation tool
- `/privacy`, `/terms`, `/cookies` — Legal & privacy policies

---

## Running Locally

### Option 1: Python (Pre-installed)
Run the included SPA development server:
```bash
python server.py 3000
```
Then visit [http://localhost:3000](http://localhost:3000) in your browser.

### Option 2: Node.js / npx
If you have Node.js installed:
```bash
npx serve -s . -l 3000
```
or
```bash
npm start
```

---

## Deploying to Production

### Vercel
Configuration is already included in `vercel.json` with SPA route rewrites:
```bash
npx vercel
```

### Netlify / Cloudflare Pages
SPA redirect rules are pre-configured in `_redirects`:
```
/* /index.html 200
```

---

## Project Structure

```
maxspace/
├── assets/                  # Bundled JS chunks, CSS, and media
│   ├── index-DH7Y4IIF.js    # Core React bundle
│   ├── index-CtoshJyd.css   # Main Tailwind stylesheet
│   └── media/               # Downloaded media (images, video, logos)
├── favicon.svg              # Studio vector favicon
├── index.html               # Main SPA entry point
├── manifest.json            # Web app manifest
├── package.json             # NPM metadata and scripts
├── server.py                # Zero-dependency Python SPA server
├── vercel.json              # Vercel deployment rewrite rules
├── _redirects               # Netlify/Cloudflare Pages redirect rules
└── tools/                   # Cloning and inspection utilities
```
