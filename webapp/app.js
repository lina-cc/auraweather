const GEOCODING_API = "https://geocoding-api.open-meteo.com/v1/search";
const WEATHER_API = "https://api.open-meteo.com/v1/forecast";

const form = document.getElementById("search-form");
const input = document.getElementById("city-input");
const dashboard = document.getElementById("weather-dashboard");
const loader = document.getElementById("loader");
const errorMessage = document.getElementById("error-message");
const errorText = document.getElementById("error-text");
const unifiedView = document.getElementById("unified-view");

form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const city = input.value.trim();
    if (!city) return;

    // Reset UI
    dashboard.classList.remove("hidden");
    loader.classList.remove("hidden");
    errorMessage.classList.add("hidden");
    unifiedView.classList.add("hidden");

    try {
        const location = await getCoordinates(city);
        if (!location) {
            throw new Error(`No pudimos encontrar la ciudad "${city}". Prueba con otro nombre.`);
        }

        const weather = await getWeatherData(location.latitude, location.longitude);
        updateUI(location, weather);
        
        loader.classList.add("hidden");
        unifiedView.classList.remove("hidden");
    } catch (err) {
        loader.classList.add("hidden");
        errorMessage.classList.remove("hidden");
        errorText.textContent = err.message || "Ocurrió un error inesperado al conectar con el servidor.";
    }
});

async function getCoordinates(city) {
    const res = await fetch(`${GEOCODING_API}?name=${encodeURIComponent(city)}&count=1&language=es`);
    if (!res.ok) throw new Error("Error en la red geográfica.");
    const data = await res.json();
    if (!data.results || data.results.length === 0) return null;
    return data.results[0];
}

async function getWeatherData(lat, lon) {
    const params = new URLSearchParams({
        latitude: lat,
        longitude: lon,
        current: "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,weather_code",
        daily: "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        timezone: "auto"
    });
    
    const res = await fetch(`${WEATHER_API}?${params.toString()}`);
    if (!res.ok) throw new Error("Error obteniendo el clima.");
    return await res.json();
}

function updateUI(location, data) {
    // Current mapping
    document.getElementById("location-name").textContent = location.name;
    document.getElementById("location-country").textContent = location.country || "Desconocido";
    
    const currentCode = data.current.weather_code;
    const { condition, emoji } = parseWeatherCode(currentCode);
    
    document.getElementById("current-emoji").textContent = emoji;
    document.getElementById("current-temp").textContent = Math.round(data.current.temperature_2m);
    document.getElementById("current-condition").textContent = condition;
    document.getElementById("current-humidity").textContent = `${data.current.relative_humidity_2m}%`;
    document.getElementById("current-wind").textContent = `${data.current.wind_speed_10m} km/h`;
    document.getElementById("current-precip").textContent = `${data.current.precipitation} mm`;

    // Forecast mapping
    const container = document.getElementById("forecast-container");
    container.innerHTML = "";
    
    const maxDays = Math.min(5, data.daily.time.length);
    for (let i = 0; i < maxDays; i++) {
        const dateStr = data.daily.time[i];
        const dateObj = new Date(dateStr + "T00:00:00");
        const dayName = new Intl.DateTimeFormat('es-ES', { weekday: 'short', day: 'numeric' }).format(dateObj);
        
        const code = data.daily.weather_code[i];
        const maxT = Math.round(data.daily.temperature_2m_max[i]);
        const minT = Math.round(data.daily.temperature_2m_min[i]);
        const emojiDay = parseWeatherCode(code).emoji;

        const card = document.createElement("div");
        card.className = "forecast-card";
        card.innerHTML = `
            <span class="f-day">${capitalize(dayName)}</span>
            <span class="f-emoji">${emojiDay}</span>
            <div class="f-temps">
                <span class="f-min">${minT}°</span>
                <span class="f-max">${maxT}°</span>
            </div>
        `;
        container.appendChild(card);
    }
}

function parseWeatherCode(code) {
    if (code === 0) return { condition: "Cielo Despejado", emoji: "☀️" };
    if ([1, 2, 3].includes(code)) return { condition: "Parcialmente Nublado", emoji: "⛅" };
    if ([45, 48].includes(code)) return { condition: "Niebla", emoji: "🌫️" };
    if (code >= 51 && code <= 67) return { condition: "Lluvia", emoji: "🌧️" };
    if (code >= 71 && code <= 82) return { condition: "Nieve", emoji: "❄️" };
    if (code >= 95) return { condition: "Tormenta", emoji: "⛈️" };
    return { condition: "Mixto", emoji: "☁️" };
}

function capitalize(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
}
