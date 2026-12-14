# Messaging Hub | Go Nexus Group

Biblioteca estática de plantillas de email. Incluye los 245 HTML originales, 15 marcas y agencias (incluidas Nexus Groups, Planet Groups y Royalton Groups como agencias independientes) y 15 flujos, sin dependencias, servidor de aplicación ni claves API.

## Publicación en GitHub Pages
1. Descomprime el ZIP. Crea un repositorio en GitHub (por ejemplo `messaging-hub`).
2. Sube el contenido de la carpeta `messaging_portal` a la raíz del repositorio, no la carpeta contenedora. Deben quedar `index.html`, `templates/`, `build.py`, `portal.template` y `.nojekyll` en la raíz.
3. En Settings → Pages, selecciona **Deploy from a branch**, rama `main`, carpeta `/ (root)` y Save.
4. Una vez publicada, abre el enlace que aparece en Settings → Pages.

**Confidencialidad:** GitHub Pages puede ser público incluso si el repositorio es privado, según el plan y la configuración. No publiques el inventario corporativo sin autorización. Para acceso restringido usa un hosting interno con autenticación o GitHub Pages con control de acceso cuando tu organización lo permita. El portal no incorpora login.

## Uso
- Catálogo: filtros de marca o agencia, flujo, idioma, variante y búsqueda por nombre/variable; lista o tarjetas; exportación CSV del resultado filtrado.
- Visualizar: desktop, móvil, datos demo, variables originales, comparación, código, copiar y descargar HTML.
- Cobertura: matriz de marca o agencia × flujo. Clic en una celda para filtrar.
- Auditoría: nombres discordantes, combinaciones con varias plantillas, variables y carpetas de idiomas vacías. La clasificación se basa en la carpeta original y el nombre del archivo; las variantes y marcas se deducen del nombre; Nexus Groups, Planet Groups y Royalton Groups se clasifican como agencias independientes. Las múltiples versiones no se consideran duplicados. No certifica implementación, traducciones ni QA del contenido.

## Actualizar biblioteca
Copia archivos en `templates/FLUJO/IDIOMA/`. Para reconstruir el índice, ejecuta `python build.py` desde la carpeta del proyecto (Python 3, sin paquetes adicionales). Si necesitas también una versión autónoma, ejecuta `python build.py --standalone`; se crea `Portal_Mensajeria.html` en la carpeta superior. Conserva las rutas existentes y revisa las reglas de clasificación en `build.py` al incorporar nuevas marcas. Los archivos originales en `templates/` no se modifican.

Para probar localmente el proyecto: `python -m http.server 8000`, después abre `http://localhost:8000`. La versión autónoma puede abrirse directamente desde el explorador de archivos.

## Límites
Los datos demo son ficticios, las imágenes de excursiones son ilustrativas y los enlaces se desactivan en las vistas previas. Los HTML descargados conservan enlaces y variables originales; no los uses como prueba de envío sin revisión. Recursos externos (logos, banners, fuentes) requieren conexión y disponibilidad de su servidor. Un navegador no reproduce exactamente todos los clientes de correo. No contiene SMS ni WhatsApp porque no estaban en el ZIP original. No se ha publicado en GitHub.
