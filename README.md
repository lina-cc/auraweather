# 🌤️ Aura Weather App

Una elegante y moderna aplicación web para obtener pronósticos meteorológicos en tiempo real utilizando la API pública de [Open-Meteo](https://open-meteo.com) y construida enteramente sin framework con **Vanilla JS, HTML5 y CSS3**. 

*(Nota: Este proyecto fue migrado desde su su versión original de CLI en Python)*

## ✨ Características

- 🔍 **Búsqueda Integrada**: Encuentra cualquier ciudad o pueblo y la app consultará las coordenadas de forma nativa.
- 💨 **Visor Unificado**: En una misma pantalla podrás ver Temperatura, Código de Clima (íconos y emojis), Viento, Precicipitación y Humedad.
- 📅 **Pronóstico Mágico de 5 Días**: Panel responsivo que lista visualmente los próximos cinco días y el riesgo por condición actual.
- 💎 **Diseño Premium**: El visor adopta una forma moderna usando técnicas de de *Glassmorphism* (panel de vidrio esmerilado translúcido) dando una profunda sensación de sofisticación y adaptación universal para pantallas pequeñas y anchas (Escritorio / Celular).

## 🛠️ Tecnologías utilizadas

- **HTML5 Semántico** - Estructura limpia.
- **Vanilla CSS3** - Degradados abstractos, `backdrop-filter` para el cristalizado y **Media Queries** para móviles. Animaciones puras en CSS con `@keyframes`.
- **Vanilla JavaScript ES6+** - Peticiones `fetch` asíncronas con uso intensivo de `async/await` implementando manejo de URLs paramétricas (`URLSearchParams`).
- **Open-Meteo API** - Base de datos de geocodificación global y modelaje meteorológico ultra-abierto.

## 🚀 Requisitos previos e Instalación

1. Clona el repositorio:
   ```bash
   git clone https://github.com/tu-usuario/aura-weather.git
   cd aura-weather
   ```

2. Y ya está. **No necesitas instalar librerías. No necesitas Node ni Python.** Nada. Es mágia del lado del cliente.

## 💻 Uso

Para ejecutar y probar la aplicación web, simplemente ubícate en la carpeta del repositorio y abre el archivo en el navegador de tu preferencia:

### Usando explorador de archivos:
Haz doble click en `webapp/index.html`.

### Usando la terminal (opcional):
```bash
# MacOS
open webapp/index.html

# Windows
start webapp/index.html

# Linux
xdg-open webapp/index.html
```

---

> El código fuente del motor antiguo del CLI en Python (`src/`, `tests/`) que incluye CLI con [Typer](https://typer.tiangolo.com) y validación de tipos con [Pydantic](https://docs.pydantic.dev/) se ha mantenido en el root del proyecto como referencia a la flexibilidad histórica de la App.
