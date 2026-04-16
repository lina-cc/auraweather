# Resumen del Proyecto de la Aplicación del Clima

## Qué Hace Mi Aplicación
Mi aplicación del clima permite a los usuarios consultar el clima actual de cualquier ciudad que ingresen. Cuando el usuario escribe el nombre de una ciudad y hace clic en el botón “Buscar”, la app utiliza la API de Geocodificación de Open-Meteo para encontrar las coordenadas de ubicación de esa ciudad. Luego, envía esas coordenadas a la API de Pronóstico del Clima (Weather Forecast API) de Open-Meteo para obtener los datos del clima actual. La app muestra la temperatura, la velocidad del viento y una breve descripción de las condiciones climáticas en un formato claro y amigable.

## Características de la Aplicación
Mi aplicación del clima incluye las siguientes características:
- Una barra de búsqueda centralizada para ingresar el nombre de una ciudad.
- Un botón reactivo para obtener (*fetch*) información del clima.
- Un área visual de resultados (*Glassmorphism*) que muestra:
  - Temperatura en grados Celsius.
  - Velocidad del viento.
  - Humedad y Precipitación.
  - Un resumen breve del cielo como “Nublado” o “Despejado”.
- Pronóstico integrado de 5 días para tener toda la visión del clima unificada.
- Mensaje automático de error en pantalla cuando no se puede encontrar la ciudad o falla la conexión.

### Capturas de Pantalla
> **Captura de Pantalla 1:** Ciudad ingresada – “Tokio”  
> *[Aquí podrás adjuntar o pegar la foto de tu app con la barra de búsqueda]*

> **Captura de Pantalla 2:** Visualización de Resultados – “Temperatura: 24 °C | Velocidad del viento: 15 km/h | Clima: Despejado”  
> *[Aquí podrás adjuntar o pegar la captura de tu app con los datos hermosos mostrándose]*

## Cómo Usé la IA
Utilicé la IA para apoyar mi proceso de codificación y diseño de arquitectura. Me ayudó a entender cómo organizar los pasos de mi aplicación lógicamente, como obtener primero la ubicación y luego consultar los datos del clima utilizando asincronía (`async/await`). La IA también me ayudó a migrar de un entorno Python a JavaScript puro, escribir funciones más simples, limpiar mi código y aplicar un diseño CSS Premium. Me aseguré de leer y comprender cada sugerencia y solo utilicé el código o componente visual que entendí completamente.

## Lo Que Aprendí y Lo Que Fue un Desafío
Aprendí a trabajar con llamadas a APIs y a escribir código estructurado en JavaScript que responde a las acciones del usuario manipulando el DOM. Fue un gran reto coordinar varios pasos en el orden correcto y mostrar resultados fluídos solo cuando ambas APIs hubieran devuelto los datos correctos. También aprendí a probar distintas partes de mi aplicación a nivel responsivo, interactuar con Flexbox y Grid, y sobretodo a manejar los errores (`try/catch`) de forma adecuada.

## Una Cosa de la que Estoy Orgulloso
Estoy orgulloso de que la aplicación funcione sin problemas desde la entrada del texto hasta la salida visual. Además, logré crear un espacio único que muestra toda la información vital del usuario (clima de hoy y pronóstico semanal) manteniendo los resultados organizados de forma elegantemente equilibrada y sin demoras.

## Una Cosa que Mejoraría
Si tuviera más tiempo, me encantaría explorar cómo almacenar las búsquedas recientes (o ciudades favoritas locales) utilizando el `localStorage` del navegador para mejorar la experiencia del usuario y que no tengan que buscar su ciudad cada vez que entran. También evaluaría implementar un botón para obtener la geolocalización automática del usuario nada más entrar a la app web.
