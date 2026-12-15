# Django Weather App — Setup & Run Guide

A simple Django project that fetches **live weather data** using the free
**OpenWeatherMap API**. Enter a city name and get temperature, humidity,
wind speed, and conditions.

---

## 1. Get a Free OpenWeatherMap API Key

1. Go to **https://home.openweathermap.org/users/sign_up** and create a free account.
2. Verify your email (check spam folder if it doesn't arrive quickly).
3. Log in, then go to **https://home.openweathermap.org/api_keys**.
4. Copy the default API key shown there (a long string of letters/numbers).
5. **Important:** A newly created key can take **10 minutes to 2 hours** to activate. If you get an "Invalid API key" error right after signing up, just wait a bit and try again.

The free tier ("Current Weather Data") allows **60 calls/minute** and **1,000,000 calls/month** — more than enough for learning/demo projects.

---

## 2. Extract the Project

Unzip `weather_project.zip` anywhere on your machine. You should see:

```
weather_project/
├── manage.py
├── requirements.txt
├── .env.example
├── db.sqlite3            (created after first migrate)
├── weather_project/       ← project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── weather/                ← the app
    ├── views.py
    ├── urls.py
    ├── models.py
    ├── admin.py
    ├── templates/weather/index.html
    └── static/weather/css/style.css
```

---

## 3. Create a Virtual Environment (recommended)

Open a terminal inside the `weather_project` folder:

```bash
python -m venv venv
```

Activate it:

- **Windows:** `venv\Scripts\activate`
- **macOS / Linux:** `source venv/bin/activate`

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs `Django` and `requests`.

---

## 5. Add Your API Key

You have **two options** — pick whichever is easier for you:

**Option A — Environment variable (recommended):**

- macOS/Linux:
  ```bash
  export OPENWEATHER_API_KEY=your_api_key_here
  ```
- Windows (Command Prompt):
  ```cmd
  set OPENWEATHER_API_KEY=your_api_key_here
  ```
- Windows (PowerShell):
  ```powershell
  $env:OPENWEATHER_API_KEY="your_api_key_here"
  ```

**Option B — Paste directly into settings.py:**

Open `weather_project/settings.py`, find this line:

```python
OPENWEATHER_API_KEY = os.environ.get('OPENWEATHER_API_KEY', 'PASTE_YOUR_API_KEY_HERE')
```

Replace `PASTE_YOUR_API_KEY_HERE` with your actual key.

> ⚠️ Never commit a real API key to a public GitHub repo. Option A is safer for real projects.

---

## 6. Run Database Migrations

(Not strictly required for this app since it has no models, but it's good practice and needed for Django's admin/auth tables.)

```bash
python manage.py migrate
```

---

## 7. Start the Server

```bash
python manage.py runserver
```

You'll see something like:

```
Starting development server at http://127.0.0.1:8000/
```

Open that URL in your browser.

---

## 8. Use the App

1. Type any city name (e.g. `Bengaluru`, `London`, `Tokyo`).
2. Click **Get Weather**.
3. You'll see temperature, "feels like", humidity, pressure, wind speed, and a weather icon.

If the city isn't found or the key isn't active yet, a friendly error message is shown instead of crashing.

---

## 9. How It Works (for your student)

- `weather/views.py` — calls `https://api.openweathermap.org/data/2.5/weather` using Python's `requests` library, passing the city name, API key, and `units=metric`.
- The JSON response is parsed and passed into the template as context.
- `weather/templates/weather/index.html` — displays the search form and results using Django template tags (`{{ }}` and `{% %}`).
- `weather_project/settings.py` — holds the API key configuration (via environment variable, with a fallback placeholder).

This is a good example of a **Django + external REST API integration** project: no database needed, just a view that calls an API and renders the result.

---

## 10. Common Issues

| Problem | Fix |
|---|---|
| `Invalid API key` | Wait up to 2 hours after signup for the key to activate. |
| `City not found` | Check spelling; try adding country code, e.g. `Bengaluru,IN`. |
| `ModuleNotFoundError: No module named 'requests'` | Run `pip install -r requirements.txt` again inside your active venv. |
| Page loads but no styling | Make sure `python manage.py runserver` is running from inside the `weather_project` folder so static files resolve correctly. |

---

Happy teaching! 🎓
