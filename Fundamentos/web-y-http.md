# DevTools

1. ¿Cuántas peticiones se hicieron en total y cuál fue la más lenta?
2. Elige una petición y anota su método (GET/POST), su código de estado (200, 301, 404...) y 2-3 headers de la respuesta.
3. ¿Qué tipo de contenido devolvió (HTML, JSON, imagen, JS)?
4. Busca una petición que devuelva JSON (filtro Fetch/XHR) y mira su contenido en la pestaña Response.


**GitHub**

1. 297 requests. La más lenta fue "https://github.com/urdodev/engineering-journal"

2. 
Request: https://github.githubassets.com/assets/CopilotImmersiveEmbedded-C9Doupyw.css
METHOD: GET
STATE_CODE: 200
HEADERS:
origin
	https://github.com
referer
	https://github.com/

3. CSS

4. https://github.com/notifications/indicator
Contenido: {"mode":"none"}


**MARCA**

1. 237 requests. La más lenta fue "https://accounts.google.com/gsi/client"

2. 
Request: https://securepubads.g.doubleclick.net/tag/js/gpt.js
METHOD: GET
STATE_CODE: 307 internal redirect
HEADERS:
accept-language:
	es-ES,es;q=0.9
referer:
	https://www.marca.com/

3. JS

4. https://e00-marca.uecdn.es/ue-nydus/dynamic-configuration.json
Contenido:
{
    "seo": [],
    "social": [],
    "bt": []
}

**UPC**

1. 55 requests. La más lenta fue "https://www.upc.edu/es/media/destacats-home/carrusel-ranquings/carrusel_cast_8.jpg"

2. 
Request: https://www.upc.edu/++theme++homeupc/assets/fonts/roboto/KFOlCnqEu92Fr1MmSU5fBBc4.woff2
METHOD: GET
STATE_CODE: 200
HEADERS:
accept-ranges:
	bytes
access-control-allow-origin:
	https://id.siteimprove.com
cache:
	HIT


3. WOFF2

4. https://privacy-proxy.usercentrics.eu/latest/es.json

Contenido:
{
    "ACCEPT": "Aceptar",
    "DEFAULT_DESCRIPTION": "Utilizamos %TECHNOLOGY_NAME% para incrustar contenido que pueda recopilar datos sobre su actividad. Le rogamos que revise los detalles y acepte el servicio para ver este contenido.",
    "DEFAULT_TITLE": "Necesitamos su consentimiento para cargar el servicio %TECHNOLOGY_NAME%.",
    "FACEBOOK_DESCRIPTION": "Utilizamos Facebook para incrustar contenido que puede recopilar datos sobre su actividad. Le rogamos que <a class=\"uc-text-embedding-inline-button uc-inline-button-more-info\" role=\"button\">revise los detalles</a> y <a class=\"uc-text-embedding-inline-button uc-inline-button-accept\" role=\"button\">acepte</a> el servicio para ver el contenido de Facebook.",
    "MAP_DESCRIPTION": "Utilizamos un servicio de terceros para incrustar contenido de mapas que puede recopilar datos sobre su actividad. Le rogamos que revise los detalles y acepte el servicio para ver este mapa.",
    "MIXCLOUD_DESCRIPTION": "Utilizamos el servicio de música Mixcloud. Este servicio puede recopilar datos sobre su actividad. Le rogamos que <a class=\"uc-text-embedding-inline-button uc-inline-button-more-info\" role=\"button\">revise los detalles</a> y <a class=\"uc-text-embedding-inline-button uc-inline-button-accept\" role=\"button\">acepte</a> el servicio para activar el servicio Mixcloud.",
    "MORE_INFO": "Más información",
    "NOT_PERMITTED_TEXT": "No se permite la carga de este contenido debido a los rastreadores ocultos al visitante. El propietario del sitio web debe configurar el sitio con su CMP (plataforma de gestión del consentimiento) para añadir este contenido a la lista de tecnologías utilizadas.",
    "PAYPAL_DESCRIPTION": "Utilizamos el proveedor de pagos PayPal. Este servicio puede recopilar datos sobre su actividad. Le rogamos que <a class=\"uc-text-embedding-inline-button uc-inline-button-more-info\" role=\"button\">revise los detalles</a> y <a class=\"uc-text-embedding-inline-button uc-inline-button-accept\" role=\"button\">acepte</a> el servicio para activar el pago mediante PayPal.",
    "POWERED_BY": "powered by <a target=\"_blank\" href=\"https://usercentrics.com/\">Usercentrics Consent Management Platform</a>",
    "RECAPTCHA_ALERT": "Najprej morate podati svoje soglasje za Recaptcha!",
    "RECAPTCHA_DESCRIPTION": "Utilizamos reCAPTCHA para comprobar la información introducida. Este servicio puede recopilar datos sobre su actividad. <a class=\"uc-text-embedding-inline-button uc-inline-button-more-info\" role=\"button\">revise los detalles</a> y <a class=\"uc-text-embedding-inline-button uc-inline-button-accept\" role=\"button\">acepte</a> el servicio para proceder.",
    "VIDEO_DESCRIPTION": "Utilizamos un servicio de terceros para incrustar contenido de vídeo que puede recopilar datos sobre su actividad. Le rogamos que revise los detalles y acepte el servicio para ver este vídeo.",
    "XING_DESCRIPTION": "Utilizamos XING Events para proporcionar nuestro servicio de venta de entradas. Este servicio puede recopilar datos sobre su actividad. Le rogamos que <a class=\"uc-text-embedding-inline-button uc-inline-button-more-info\" role=\"button\">revise los detalles</a> y <a class=\"uc-text-embedding-inline-button uc-inline-button-accept\" role=\"button\">acepte</a> el servicio para acceder al servicio de venta de entradas."
}
