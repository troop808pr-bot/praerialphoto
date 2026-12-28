# PRAP — Registro de publicación PROD v0.2.11

Fecha: 28 de diciembre de 2026 (AST). Marco AM Data PR. El PM informó que verificó DEV en móvil y funciona muy bien, y autorizó explícitamente la publicación de v0.2.11 después de conocer las limitaciones de medición de rendimiento.

## Versiones y despliegue
- DEV probado: 7cf6de77991e6bebf3be44d16eeafaafc3d1c9a5; documentación QA: ea0327700f7e1507d54beada66400034c39fc88a.
- PROD anterior / rollback: 5d21d84c33a62e9af9f1c87048bd887611b2e939 (v0.2.10); árbol 7d3c0b50defcc9f7a601c979aeec3fa52de1d002.
- PROD publicado: 9ea05b6f9748465d977e508081f246b3f8dcab77; destino GitHub Pages main / https://praerialphoto.com/.
- Workflow pages build and deployment #52375742006: completed, success. Se promovieron los HTML generados por el build PROD del candidato probado y los nueve blobs multimedia aprobados, sin publicar archivos DEV. Los originales, CNAME, robots y sitemap se conservaron. Sin cambios de DNS, portales, seguridad, recursos pagos o datos. Rollback disponible mediante un nuevo commit que restablezca el árbol anterior, no force push.
- Pruebas antes de publicar: test-seo.py DEV y PROD-local PASS; test-home-media.mjs PASS.

## QA posterior a publicación
- Home y /geoviewer.html HTTP 200; HTML publicado coincide byte por byte con build PROD. Meta robots index, follow, canonical HTTPS de cada una, sin X-Robots-Tag noindex en respuestas.
- robots.txt y sitemap.xml: byte por byte idénticos al candidato y al baseline; solo las dos URL públicas de producción. Sin cambios a los controles de los portales privados o DEV.
- Los cinco archivos MP4 optimizados y poster hero descargados desde el dominio oficial coinciden byte a byte con los probados. Los originales permanecen disponibles en la revisión anterior y el árbol nuevo.
- Navegador Chromium: Home hero desktop 1920×1080, readyState 4, paused=false, currentTime 5.2861 s; tres reels fuera de pantalla src=null, paused=true, readyState=0. Al abrir GeoViewer, Home se oculta y todas las fuentes desaparecen; footer PROD v0.2.11. Regreso a Home restablece solo hero. Links de login clientes/admin intactos; no se realizaron pruebas de sesión ni acceso privado.
- Reducción del tamaño potencial de archivos iniciales: 35.36 MB → 2.74 MB escritorio o 2.01 MB móvil (92.3%/94.3% de reducción frente a cuatro videos; no equivalen a mejora de tiempo). Pérdida ligera de detalle fino por compresión comunicada, original preservado.
- Google Search Console: no se solicita reindexación/validación de un bloqueo intencional, ya que este lanzamiento no cambia las directivas SEO de producción. Medición de Core Web Vitals, primer fotograma y dropped frames aún pendientes; no se promete indexación inmediata ni tiempo específico. El QA móvil en DEV fue reportado por el PM, sistema/modelo y prueba de producción física no verificados.
- Estado final: publicado y verificado en producción. DEV sigue separado. 
