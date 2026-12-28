# PRAP — QA en vivo, DEV v0.2.11

Fecha: 2026-12-28 (AST). Marco AM Data PR v1.3.0 / RELM.
- DEV: https://prap-website-dev.pages.dev/
- Candidato desplegado: 7cf6de77991e6bebf3be44d16eeafaafc3d1c9a5
- Deployment DEV: 8b2a78ca-e02c-4d2d-a325-2a96e9852608 (Cloudflare Pages, proyecto prap-website-dev, branch dev/geoviewer-navigation, estado deploy/success/canonical). No es el sitio de producción.
- Baseline DEV: cf9e395afd88b26212ebae06c1e7f34a24f80546; deployment de rollback 38553fd6-6827-40d1-8c2f-eb8055921237.
- PROD main verificado sin cambio: 5d21d84c33a62e9af9f1c87048bd887611b2e939; Home pública continúa PROD v0.2.10 y Hero_2.mp4. Sin modificaciones de PROD, DNS, autenticación, portales, datos o recursos pagos.

## Resultado de tamaños (bytes exactos, no tiempos de carga)
| Recurso | Antes | DEV |
|---|---:|---:|
| Portada desktop | 15,188,456 | 2,736,186 |
| Portada móvil | 15,188,456 | 2,009,471 |
| Reel 1 | 6,461,203 | 2,024,600 |
| Reel 2 | 6,918,266 | 1,472,912 |
| Reel 3 | 6,791,890 | 2,062,917 |
| Poster hero | Ninguno | 42,240 |

35,359,815 bytes de archivos de video inicialmente habilitados antes; candidato activa solo 2,736,186 B desktop (92.3% menos) o 2,009,471 B móvil (94.3% menos) + poster. No confundir tamaño de archivo con transferencia de red real ni aceleración temporal. Hero conservó 565 cuadros a 30 fps y duración de video 18.833 s; desktop 1920×1080 y móvil 1280×720. Reels 720×1280, 240 cuadros a 30 fps. Todos H.264, sin audio, Fast Start (moov offset 32 antes de mdat). Originales conservados en Git. Comparación visual de muestras desktop y reel: misma composición/color, ligera pérdida de detalle fino; se requiere aceptación visual del PM. El límite de 4 MiB por solicitud de la herramienta Cloudflare motivó el ajuste de tamaños; cinco videos optimizados se sirven desde DEV, no desde PROD.

## Evidencia del navegador Chromium remoto (1363×936)
| Escenario de regresión | Resultado observado | Estado |
|---|---|---|
| Abrir Home en la parte superior | Hero src assets/hero-desktop-v0211.mp4, paused=false, readyState=4, 1920×1080, currentTime 8.19s. Tres reels top 4336px, src=null, paused=true, readyState=0. | PASS |
| Scroll a reels | Hero src=null/paused=true; tres reels visibles src local, paused=false, readyState=4, 720×1280, currentTime alrededor de 6.3 s. | PASS |
| Home → GeoViewer (nav) | Home hidden=true, Geo visible, cuatro src=null, paused=true, readyState=0. | PASS |
| GeoViewer vista 3D ilustrativa | 3D Model seleccionado, 2D desactivado, cuatro fuentes Home ausentes. | PASS |
| GeoViewer → Home | Hero vuelve a reproducción, readyState=4; tres reels sin fuentes. | PASS |
| Acceso directo /geoviewer.html | Geo visible; sin poster hero, sin fuentes Home, noindex/nofollow y canonical PROD correcto. | PASS |
| Vista de portada | Mantiene estilo, logo, título y video de fondo; versión DEV visible en pie de página. | PASS |
| Simulación determinista Node | Desktop/móvil, carga diferida, suspensión y reactivación, desmontaje al salir, reduced-motion, Save-Data, rechazo autoplay, ausencia de IntersectionObserver. | PASS (simulado, no todos los casos en equipo físico) |
| Builds estáticos DEV/PROD-local | test-seo.py PASS; PROD-local jamás publicado. | PASS |

## HTTP verificado en DEV
- Home y GeoViewer HTTP 200; X-Robots-Tag noindex, nofollow; meta robots correcto; canonical HTTPS producción. robots.txt HTTP 200; sitemap.xml DEV HTTP 404, sin sitemap público.
- HTML Home servido coincide byte a byte con el build. Descarga de cinco nuevos MP4 y poster hero coincide byte a byte con los archivos candidatos. Video content-type video/mp4, Cache-Control public,max-age=31536000,immutable, noindex/nofollow.
- Range: bytes=0-65535 devolvió HTTP 200 con video completo (2,736,186 bytes), tanto en alias DEV como URL del deployment. No se verificó HTTP 206 a través del entorno de prueba. El video sí reprodujo en navegador y Fast Start está confirmado. Evaluar capacidad de rangos si se requiere seek o si persiste buffering.
- PORTAL/admin: links conservados; no ingreso ni cambios de autenticación ni datos privados.

## Gate / próximos pasos
PASS para optimización funcional y QA enfocado web desktop en DEV. Core Web Vitals de campo, duración exacta hasta primer fotograma y fotogramas perdidos no medidos; PageSpeed/Lighthouse y dispositivo físico Android/Chrome + iOS/Safari pendientes. Probar primer acceso sin caché en ambos tamaños, calidad visual de pantalla grande y redes lentas, confirmar aceptación PM. No se garantiza porcentaje de mejora en segundos. No publicar PROD hasta autorización explícita y cierre de evidencias materiales conforme a AM Data PR.
