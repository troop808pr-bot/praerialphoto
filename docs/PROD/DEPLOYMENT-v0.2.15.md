# PRAP — PROD v0.2.15
- Date: 28 December 2026 AST. PM explicitly approved publication including footer revision.
- DEV candidate 10e038dd68866dc8f73d65803b76ac0bf1e0688a; Cloudflare Pages deployment 81072b02-6c5f-43da-87ce-bd286bf59ba7 succeeded.
- PROD commit 09eeed777665af0af3976cd0893cb3ef8bceeb26; GitHub Pages workflow 52432760576 completed successfully. Previous tree 27d87c0e2b7f2386a02ada4b9c4cd52ba2464274 remains the rollback baseline via a new commit.
- Only changed PROD paths: index.html, geoviewer.html, assets/photogrammetry-3d-v0213.webp. All preexisting assets, CNAME, robots.txt and sitemap.xml preserved; no private portal changes.
- Shared footer: copyright centered, 9px environment/version label bottom-right; bilingual copy. New image and lower-right Explore CTA preserved.
- Live QA: both public HTML pages and WebP matched candidate byte-for-byte, HTTP 200; robots/sitemap matched approved content; meta robots index, follow; no HTTP noindex on public pages. DEV remained noindex. Browser verified card image, CTA placement, Spanish translation, panorama open/close, PROD footer. No physical-mobile QA or authenticated portal session testing in this release. No SEO directives changed; no GSC revalidation submitted.
