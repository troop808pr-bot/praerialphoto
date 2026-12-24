# Geo Viewer marketing page — DEV 0.1.0
Scope: add a bilingual public-facing page to the existing PRAP website DEV, replacing the selector with a link to geoviewer.html. Approved mockup 2026-12-24.
Production excluded. No D1, R2, database or authentication modifications. The client and administrator links navigate to the existing independently authenticated portals only when clicked; no credentials are collected by this page.
All construction imagery is illustrative; viewer is an interface demonstration, not an actual georeferenced dataset or live measurement tool. No customer data is included.
DEV deployment target: prap-website-dev; previous production-of-DEV deployment e8a44f9b-56b8-4510-86f3-f86c8fcc4549. Unchanged videos referenced from that immutable DEV release in the direct upload copy, not copied. Keep source video paths relative for future release. No production DNS or deployment changes.
Rollback: revert DEV deployment to prior deployment and revert DEV branch commit as authorized.
Acceptance pending: PM visual review and real browser/mobile checks. Production release requires separate explicit approval.

## DEV 0.2.0 — integrated section
The original index.html is the sole navigation shell. #geoviewer mounts the Geo Viewer template; #prap-geo and other section anchors are deep links. Original nav and mobile overlay are reused. Home links restore home; prior geoviewer.html redirects to the integrated section. The demonstration is mounted only on Geo Viewer visits and removed on exit; home videos are paused and unloaded during Geo Viewer navigation. Existing client login remains unchanged. Desktop and a simulated mobile viewport are to be checked before PM approval. No production publication.
