# Traspaso: web de la Iglesia Faro de Luz (para Claude Code)

Resumen de la conversación anterior (sesión en la nube de Claude) para continuar en Claude Code local.
**No contiene contraseñas, tokens ni enlaces de sesión.** Quien continúe no debe pedirlos ni pegarlos en el chat.

## Objetivo
Rehacer farodeluzradio.com (Iglesia Faro de Luz — Asambleas de Dios; emisora «Faro de Luz Radio») como una web de radio cristiana
luminosa, profesional y buena en celular. Referencia de estructura (sin copiar textos, logos ni programas): radiocristianos.com.
Verso de identidad: «Yo soy la luz del mundo» — Juan 8:12. Colores del logo: azul marino, dorado, celeste, blanco y acento rojo.

## Decisiones del dueño
- **Nada de WordPress ni Elementor.** HTML5 + CSS (con plantillas Jinja y algo de JS para menú y carrusel).
- Quiere un **panel** para subir noticias, mensajes del pastor, horarios, teléfono, etc.
- La **Biblia debe vivir dentro de la web nueva**, no en el sitio viejo.
- Quiere que todo se haga desde BanaHosting si es posible.
- **No tocar producción** hasta revisar la vista previa y autorizar. Antes: verificar una **copia de seguridad recuperable** (archivos + base de datos) del sitio actual.
- El VPS y AzuraCast quedan para otra etapa. No instalar ni modificar nada en el VPS.

## Reglas de contenido (siguen vigentes)
- La radio **no existe todavía**: mostrar «Próximamente / En preparación». Sin emisión simulada, sin oyentes, sin botón de play funcional.
- Las actividades (lunes Matutino, martes Vigilia, miércoles Estudio bíblico y discipulado para nuevos creyentes, jueves Retiros y talleres de enseñanza bíblica,
  viernes Cultos de ministerios, sábado Culto de niños, adolescentes y jóvenes, domingo Cultos evangelísticos) son de la **iglesia**, no programas de radio. Sin horarios inventados.
- No inventar mensajes del pastor, noticias, redes sociales, donaciones, apps ni grupos de WhatsApp. Si falta contenido: sección preparada y avisada.
- Contacto publicado: farodeluzradio.com@gmail.com · C/ Principal Padre Granero, No. 10.
  El sitio viejo muestra **dos teléfonos distintos** ((808) 935-3870 y (914) 937-6019): **no publicar ninguno sin confirmación**.
- Las 4 fotos de la propuesta (ZIP) son de banco: se muestran como «Imagen ilustrativa». Faltan fotos reales de la iglesia.
- Nunca mostrar ni copiar contraseñas, claves, tokens o archivos .env.

## Estado del trabajo (rama `claude/jolly-feynman-5o4df6`, sin PR abierto)
Todo subido y con `ruff` + 13 pruebas en verde (`pytest -q`).
- `faro/` — app FastAPI independiente (no toca `main.py`, que es HR Media Tube):
  - `app.py` rutas públicas y panel `/admin` · `db.py` SQLite (se crea sola) · `seguridad.py` login con `FARO_ADMIN_PASSWORD`, cookie firmada, CSRF, límite de intentos
  - `biblia.py` + `data/biblia/` — **Reina-Valera 1909 (dominio público)**, 66 libros, búsqueda. RVR1960 **no** se incluye (derechos de autor).
  - `templates/`, `static/` (CSS, JS, imágenes WebP), `tools/construir_biblia.py`
  - Panel: noticias (con foto), mensajes del pastor (enlace YouTube), horarios, versículos, ajustes (correo, dirección, teléfono, pastor, «Quiénes somos», URL del reproductor de la radio; vacío = «Próximamente»).
- `passenger_wsgi.py` + `requirements-cpanel.txt` — entrada para cPanel (adaptador `a2wsgi`, probado en local).
- `docs/DESPLIEGUE_FARO.md` — guía para Railway **y** para cPanel «Setup Python App».
- Vista previa estática privada (artifact): https://claude.ai/artifact/EoTWXZ2zMkVoazTVeVKdSy (solo lectura; el panel real no corre ahí).

Variables de entorno: `FARO_ADMIN_PASSWORD` (el panel queda desactivado sin ella), `FARO_SECRET`, `FARO_DATA_DIR` (carpeta fuera de `public_html`), `FARO_INSECURE_COOKIES=1` solo en local.
Nota: la zona horaria de la fecha «hoy» del panel está fija en America/Santo_Domingo (suposición por la dirección; confirmar).

## Hallazgos del sitio actual
- WordPress 7.1.4 + Elementor 3.34 (tema royal-elementor-kit) con muchas páginas y entradas de plantilla (Digital Marketing, SEO, testimonios y noticias ficticias): **no migrar**.
- Páginas reales: «Mensajes del Pastor(a)» (carga videos de una lista de YouTube con script propio y una clave de API en el código fuente: no copiarla) y «La Biblia» (lector RVR1960 propio).
- Texto real conservado: «Por qué estudiar la Biblia», lema «Iluminando vidas a través de la Palabra de Dios, llevando esperanza a cada corazón.», las 7 actividades.

## Hosting (BanaHosting)
- Servidor cPanel: `bh8920.banahosting.com`. Plan con LiteSpeed.
- El soporte de BanaHosting (Wilson Baez) confirmó que **el plan sí permite apps Python** y que el aviso «Apache Passenger is required» en Setup Python App **se puede ignorar**.
  Las apps corren en modo WSGI; FastAPI necesita `a2wsgi` (ya incluido en `passenger_wsgi.py`).
- Ya existe una app **`hrmediatube`** (hrmediasys.farodeluzradio.com, Flask): **no tocarla**.
- La sesión en la nube **no pudo** conectar con cPanel: el puerto 2083 se corta desde su red. Por eso se pasa a Claude Code local.
- cPanel ofrece «Conexión MCP» (WebPros). Configuración (el `clientId` es público, no es secreto):
  ```json
  {"mcpServers":{"webpros-mcp":{"type":"http","url":"https://mcp.webpros.com/api/mcp","oauth":{"callbackPort":64474,"clientId":"Hf3QmY8LpRs2KaV7NxTwJe6CgUz9BdMiP4vXnLq1Zo"}}}}
  ```
  Guardar como `.mcp.json` local (no subir a git) y autenticar con `/mcp`. No se sabe aún qué herramientas expone.

## Siguientes pasos
1. Autenticar `webpros-mcp` (lo hace el dueño en el navegador). Ver qué herramientas trae.
2. **Solo lectura primero:** inspeccionar el hosting, versión de Python disponible (**≥ 3.10** requerido), y **verificar que exista copia de seguridad** de archivos y base de datos del sitio actual.
3. Crear una app Python **nueva** en un subdominio de prueba (p. ej. `prueba.farodeluzradio.com`) con la carpeta `faro/` y `passenger_wsgi.py`; `requirements-cpanel.txt` en pip install.
   `FARO_ADMIN_PASSWORD` y `FARO_SECRET` los pone el dueño a mano.
4. Probar `/`, `/biblia`, `/admin` y que los datos persistan tras reiniciar.
5. **Solo con autorización explícita:** apuntar el dominio principal. Hasta entonces el sitio viejo sigue publicado.
6. Pendientes de contenido (vía panel): teléfono confirmado, nombre del pastor, historia de la iglesia, fotos reales, lista de YouTube de mensajes, horarios.
7. Opcional pedido: botón de copia de seguridad descargable en el panel; abrir PR siguiendo `AGENTS.md` (revisión cruzada, `ruff` + `pytest`).

## Pendiente de limpieza
En la sesión en la nube se guardó un credencial de cPanel en el entorno («Network secrets»). Ya no se necesita: **borrarlo** en los ajustes del entorno. Recomendable cambiar la contraseña de cPanel si hubo dudas.
Tampoco reutilizar enlaces `cpsess…` de cPanel: son llaves de sesión.

## Flujo del repo (AGENTS.md)
Ramas propias, sin push a `main`, un PR pequeño por cambio, revisión de la otra IA, `ruff check . && pytest -q` en verde antes del PR.
