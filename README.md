

# Skyly - Django Weather App 

A simple and clean Django project that fetches real-time weather information using the OpenWeatherMap Public API.
The user can search for any city, and the app displays current temperature, weather conditions, humidity, wind speed, pressure, and more.

## About This Project

This project serves as a practical example of how to integrate a public API into a Django application.

### It demonstrates:

1. How to send API requests from a Django view

2. How to handle and parse JSON responses

3. How to pass external API data to HTML templates

4. How to build a responsive front-end UI using Django templates and CSS

5. How to convert raw API data (Kelvin, Unix time) into readable values (Celsius, human timestamps)

### This makes the repository useful as:

1. A learning resource for beginners

2. A reference project for API integration

3. A starting point for building data-driven Django apps

4. A clean Django public API example project

---

## Features

* Search weather by city name
* Displays current temperature, minimum/maximum temperature, humidity, pressure, and weather description
* Responsive design suitable for all screen sizes
* Uses OpenWeatherMap API for live data

---

## Technologies Used

* Django (Python)
* HTML, CSS
* Requests library (Python)
* OpenWeatherMap API

---

## Project Structure

```
WeatherApp/
│── project/
│    ├── app/
│    │    ├── views.py
│    │    ├── urls.py
│    │    ├── templates/
│    │    │     └── home.html
│    │    └── static/
│    │          └── styles.css
│    ├── settings.py
│    └── urls.py
│
└── manage.py
```

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone <repository-link>
cd WeatherApp
```

### 2. Create and activate a virtual environment

```bash
python -m venv myenv
myenv\Scripts\activate
```

### 3. Install required packages

```bash
pip install django requests
```

### 4. Add your API key

Open `views.py` and update:

```python
api_key = 'YOUR_API_KEY'
```

### 5. Run the Django development server

```bash
python manage.py runserver
```

Open the browser and navigate to:

```
http://127.0.0.1:8000/
```

---

## Future Improvements

* Add a 5-day forecast section
* Background changes based on weather conditions
* Auto-detect user location
* Improve UI with charts or icons

