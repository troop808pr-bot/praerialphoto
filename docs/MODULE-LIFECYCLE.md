# Module lifecycle — DEV
| Component | State | Behavior |
|---|---|---|
| Marketing landing | Active | Static files served on visit |
| Geo Viewer demonstration | Active on page visit | Local presentation of illustrative images; no remote model or measurements |
| Secure client portal | Standby | Open independently on explicit request; no iframe, preload, data sharing or login API |
| Administrator portal | Standby | Explicit separate navigation only |
No scheduled/background modules or persisted data. Disabled/archived administration states not applicable to this static page. Existing portal unchanged.

## Home videos — v0.2.11
| State | Required behavior |
|---|---|
| Home visible, hero in viewport | Attach one selected rendition, muted inline autoplay; poster fallback |
| Reel approaching viewport | Poster only; if previously played, paused source may remain while within 220px |
| Reel visible | Attach its source on demand, play muted |
| Outside warm zone | Pause, remove source, reset load to release decoder/fetch |
| Hidden tab/pagehide, GeoViewer active | Stop and detach all Home videos; disconnect observers/scroll listener on route exit |
| Reduced motion / Save-Data | Static poster only, zero video source |
| Autoplay denied | Poster, no repeated attempts until new attachment |
