# PRAP production release v0.2.18
Date: 2026-12-29 (Puerto Rico)
Approval: Ángel explicitly authorized production promotion following DEV review.
DEV source commit: 7191bf7f3bdf437fcfcbb85799a9534bd07e1132
DEV deployment: dc52b271-474f-483c-9e8f-6ea6e97a407a
Previous production commit / rollback baseline: 09eeed777665af0af3976cd0893cb3ef8bceeb26

Scope: full-width Mapping & Photogrammetry home banner after the gallery, centered mobile content, bilingual Explore Services link, one-time scroll reveal and smooth internal anchor navigation within public GeoViewer. No new media, external dependencies, database, credentials, private portal, or DNS changes.

Pre-release QA: production HTML generated from approved DEV source; canonical URLs and index/follow verified; existing sitemap/robots/CNAME unchanged; JS syntax passes; same existing asset references; DEV static and live desktop tests passed for service navigation, 2D/3D, zoom, comparison slider, and panorama open/close. Mobile CSS reviewed; real-device visual QA not independently performed. PM authorized release with that caveat.

Promotion: stage both HTML files on release branch, then advance main together. GitHub Pages publishes main. Post-deployment check live home, GeoViewer, metadata and navigation. Rollback if necessary by restoring both prior HTML blobs from baseline in a new commit; preserve current assets and DNS.
