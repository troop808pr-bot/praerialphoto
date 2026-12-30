# PRAP PROD v0.2.19
Date: 2026-12-29 (Puerto Rico)
Approval: Ángel explicitly approved the DEV preview and requested production promotion.
DEV source: 78690f3a29fd85a9ee467a108122e2563f0be79d
DEV deployment: fa9b7b78-bd3b-488f-8bc9-662b25603601
Rollback baseline: d8257145335b32ebcb15776d61a7caf020d6f4f7 (PROD v0.2.18).
Change: move the existing Mapping & Photogrammetry banner after Print Store, immediately before Work With Me. All text, style, mobile styling, visual assets, animations and navigation retained. QA verified exact code diff limited to relocation and version, HTML order, canonical URLs, index/follow, unchanged sitemap, robots and CNAME, JavaScript syntax and DEV desktop CTA. No client/admin portal changes. Release both generated HTML files together; validate public domain following GitHub Pages deployment. Rollback: restore previous HTML files in new commit.
