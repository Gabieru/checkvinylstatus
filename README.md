# Vinyl Stock Tracker Bot 🎵

Un script de Python diseñado para monitorear la disponibilidad de un disco de vinilo en una tienda online utilizando web scraping. Ideal para no perderte ese lanzamiento limitado o reposición de stock de tu disco favorito. 

Cuando el bot detecta que el artículo vuelve a estar disponible (en stock), realiza una serie de acciones inmediatas para asegurar que puedas realizar la compra a tiempo.

## ✨ Características

- **Web Scraping en Tiempo Real:** Revisa el sitio web del producto en intervalos regulares.
- **Múltiples Métodos de Detección:** Analiza el HTML en busca de disponibilidad mediante:
  - Metadatos estructurados (JSON-LD `InStock`).
  - Clases CSS específicas de la tienda (`in-stock`, `Disponible`).
  - Botones de compra activos (`add-to-cart`).
- **Notificaciones por Telegram:** Envía un mensaje automático con el enlace directo al producto a través de un bot de Telegram a todos los usuarios que hayan interactuado con el bot.
- **Alertas Locales:** 
  - Abre automáticamente la URL del producto en tu navegador predeterminado.
  - Emite un sonido de alerta en tu computadora para llamar tu atención de inmediato.
- **Evasión Básica de Caché:** Añade parámetros aleatorios a la URL para asegurar que se obtenga la versión más reciente de la página y no una versión guardada en caché.

## 🛠️ Tecnologías Utilizadas

- **Python 3.x**
- **Requests:** Para realizar las peticiones HTTP a la tienda.
- **BeautifulSoup4 (bs4):** Para parsear y extraer información del HTML.
- **python-dotenv:** Para manejar las variables de entorno de forma segura.
- **Librerías estándar:** `time`, `random`, `webbrowser`, `winsound` (solo Windows).

## 🚀 Instalación y Uso

1. **Instala las dependencias:**
   ```bash
   pip install requests beautifulsoup4 python-dotenv plyer
   ```

2. **Configura las variables de entorno:**
   Crea un archivo llamado `.env` en la raíz del proyecto y añade las siguientes variables con tus propios datos:
   ```env
   TOKEN="TU_TOKEN_DE_TELEGRAM_BOT"
   URL_TEST="https://www.tienda.cl/producto-de-prueba/"
   URL_OBJETIVO="https://www.tienda.cl/producto-que-quieres-comprar/"
   ```
   > **Nota:** Para obtener el `TOKEN` de Telegram, debes crear un bot utilizando el [BotFather](https://core.telegram.org/bots#botfather).

3. **Ejecuta el script:**
   ```bash
   python check.py
   ```

## ⚙️ Configuración Adicional

Puedes ajustar la frecuencia de las consultas modificando la variable `INTERVALO` directamente en el archivo `check.py` (por defecto está configurado en 40 segundos).

```python
INTERVALO = 40 # Segundos entre cada comprobación
```

## ⚠️ Descargo de Responsabilidad

Este script fue creado con fines educativos y de uso personal. Por favor, asegúrate de revisar y respetar los Términos de Servicio (TOS) y el archivo `robots.txt` del sitio web que planeas monitorear. Realizar demasiadas peticiones en un corto periodo de tiempo puede resultar en el bloqueo de tu dirección IP (el script incluye un manejo básico de errores 403 para pausarse si es bloqueado).

## ⚙️ Configuración Adicional

Si deseas que el script se ejecute en segundo plano y no se cierre al cerrar la terminal, puedes usar `pythonw` en lugar de `python`:

```bash
pythonw check.py
```
