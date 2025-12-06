# 🌤 Weather App in a Docker Container

## 🎯 Objective
To create a simple weather forecast application that fetches real-time data using OpenWeatherMap API and runs inside a Docker container.

## ⚙️ Tools & Technologies
- Python
- OpenWeatherMap API
- Docker

## 🪜 Steps to Run
1. Get your free API key from https://openweathermap.org/api
2. Build Docker image:
   ```bash
   docker build -t weather-app .
   ```
3. Run container:
   ```bash
   docker run -it weather-app
   ```
4. Enter a city name to get weather info.

## 🧾 Output Example
```
Enter city name: Guwahati
🌤 Weather in Guwahati: clear sky
🌡 Temperature: 28°C
💧 Humidity: 60%
```

## 📘 Author
Mini Project - Cloud Computing Practicals
