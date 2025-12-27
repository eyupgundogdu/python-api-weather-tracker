# Weather Assistant (Python API Project)

This is a Python-based weather application that fetches real-time weather data from the **OpenWeatherMap API**. It demonstrates Object-Oriented Programming (OOP), API integration, and JSON parsing.

## Author

- **Name:** Ahmet
- **University:** TSI (Transport and Telecommunication Institute), Riga, Latvia
- **Major:** Computer Science (2nd Year Student)

## Features

- Fetches live weather data for any city worldwide.
- Converts temperature from Kelvin to Celsius.
- Handles API errors (Invalid keys, City not found) gracefully using `try-except` blocks.
- Uses a custom `Weather` class for organized data management.

## Technologies Used

- **Language:** Python 3.x
- **Library:** `requests` (for HTTP API calls)
- **API:** [OpenWeatherMap](https://openweathermap.org/)

## Installation

1. Clone the repository or download the source code.
2. Install the required library:
   ```bash
   pip install requests
   ```

## How to Run

1. Get your API Key from OpenWeatherMap.
2. Replace `my_api_key` in `riga_weather_app.py` with your key.
3. Run the script:
   ```bash
   python riga_weather_app.py
   ```
