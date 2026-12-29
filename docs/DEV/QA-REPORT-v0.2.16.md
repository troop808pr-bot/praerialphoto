# PRAP DEV v0.2.16 — Home mapping feature
Date: 2026-12-29
Scope: DEV only. Production authorization remains pending.
- Added a bilingual Mapping & Photogrammetry banner after Breathtaking Perspectives, before The Vision.
- Reused geoview-hero.webp (371176 bytes), lazy-loaded; no new media, external dependencies, or video.
- Existing language selection retained for ordinary CTA clicks through the existing GeoViewer hash router; canonical destination geoviewer.html#prap-services.
- Responsive CSS with separate small-screen image positioning and overlay, keyboard focus, reduced motion.
- Verified generated DEV home/GeoViewer markup: section order, CTA, EN/ES translation keys, lazy image, 9 gallery photos, existing GeoViewer visibility and noindex, version and omitted sitemap. JavaScript syntax checks passed.
- All 19 existing assets matched repository revision and Cloudflare asset availability; no changes to their contents.
- Browser runtime QA local unavailable (Chromium binary missing). Visual review and live interactive QA pending.
- Rollback: previous DEV deployment 81072b02-6c5f-43da-87ce-bd286bf59ba7.
