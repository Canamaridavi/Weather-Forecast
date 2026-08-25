# 🌤️ Weather Forecast

---

### About the Project
Desktop weather forecast application built in Python with a graphical interface using **CustomTkinter** and the **OpenWeatherMap API**. The project uses **Object-Oriented Programming (OOP)**.

### Features
- Search weather for any city in the world
- Displays current temperature and feels like
- Displays humidity and weather description
- Emojis representing current weather
- Display color changes according to temperature
  - 🔵 Blue → below 15°C
  - 🟢 Green → between 15°C and 25°C
  - 🟠 Orange → above 25°C
- Error handling for invalid city

### Technologies Used
- Python 3.14.6
- CustomTkinter
- Requests
- Python-dotenv
- OpenWeatherMap API

### How to Run

**1. Clone the repository:**
```bash
git clone https://github.com/Canamaridavi/Weather-Forecast.git
```

**2. Install dependencies:**
```bash
pip install customtkinter requests python-dotenv
```

**3. Set up your API key:**
Create a `.env` file in the project root based on `.env.example`:
```
API_key=your_api_key_here
```
You can get a free key at [OpenWeather](https://openweathermap.org).

**4. Run the program:**
```bash
python Weather.py
```

⚠️ Note

After generating a new API key on OpenWeatherMap, it may take a few minutes up to 2 hours to activate. If you get a 401 Invalid API key error right after creating your key, wait a bit and try again.

### Project Structure
```
Weather-Forecast/
│
├── weather.py   # Main code
├── .env.example # Example environment file
└── README.md    # Documentation
```

### Concepts Applied
- Object-Oriented Programming (OOP)
- REST API consumption with `requests`
- Graphical Interface with CustomTkinter
- Exception handling with `try/except`
- Environment variables with `python-dotenv`

---

Developed by **Davi Canamari dos Santos** 🚀