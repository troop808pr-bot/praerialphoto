# PRAP v0.2.11 — DEV candidate QA
Date: 2026-12-28 (AST). Baseline DEV commit cf9e395afd88b26212ebae06c1e7f34a24f80546; PROD main before work 5d21d84c33a62e9af9f1c87048bd887611b2e939.
Scope: website Home media life cycle, visual design preserved, SEO retained. No portal, private data, auth, DNS, backend or production publishing. 
- PASS: Node deterministic tests (scripts/test-home-media.mjs).
- PASS: static SEO tests for generated DEV and local PROD trees (scripts/test-seo.py).
- PASS: optimized MP4 validated via FFprobe and atom inspection, originals unchanged; desktop and reel side-by-side frames inspected; slight loss of fine detail from compression, PM visual acceptance pending.
- PENDING: real deployed DEV browser verification, network headers/byte-range, desktop and mobile responsive playback, navigation, regression, real-device Safari and measured Core Web Vitals.
Rollback: revert to existing DEV deployment 38553fd6-6827-40d1-8c2f-eb8055921237 if candidate fails; source branch baseline above. Do not publish PROD without explicit PM approval; gate includes evidence and approved visual QA. 
