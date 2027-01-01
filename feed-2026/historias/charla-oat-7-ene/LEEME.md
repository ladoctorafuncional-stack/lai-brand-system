# Historias charla «Test de Ácidos Orgánicos» · Lindsay Goddard · 7 de enero (LAI × BioReferencia)
`1.png`–`5.png` (1080×1920) · `2-fondo-natural.png` = la 2 con el fondo original de la foto (por si se prefiere sin recorte).
Código: `build_oat.py` (genera y renderiza) · `auditar_oat.py` (auditor + medidas en px).
Las fotos de personas y las imágenes de terceros NO están en este repositorio público; viven en Drive, carpeta «Historias charla OAT Lindsay - material para diseño», `material-charla-oat.zip`.
Para regenerar: descomprimir el zip y `OAT_ASSETS=<carpeta>/imagenes OAT_FOTO=<…>/lindsay-foto.jpg OAT_CORTE=<recorte.png> OAT_OUT=<salida> python3 build_oat.py` y luego `python3 auditar_oat.py`.
El recorte de Lindsay se hizo con segmentación local (sin IA generativa); solo se tocó el canal alfa del borde, nunca cara, pelo ni ropa.
Cambios frente al modelo de Ana Sabater: textos, foto y fecha; logos desde y=250 (banda y contenido +46 px); «Test de» en lila más claro y «de asistir:» en azul de marca (el periwinkle del modelo no llegaba a 7:1 de contraste).
