import tkinter as tk
from tkinter import messagebox
import requests

# ===== CONFIG =====
API_KEY = "PASTE_YOUR_OPENWEATHER_API_KEY"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather?q=Delhi&appid=d0d81bdd9babf69b11b2bdcf1888a0cb&units=metric"

# ===== FUNCTION =====
def get_weather():
    city = city_entry.get().strip()

    if not city:
        messagebox.showerror("Input Error", "Please enter a city name")
        return

    try:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(BASE_URL, params=params, timeout=10)
        data = response.json()

        if response.status_code != 200:
            messagebox.showerror("Error", data.get("message", "City not found"))
            return

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"].title()
        wind = data["wind"]["speed"]

        result_label.config(
            text=f"📍 {city.title()}\n\n"
                 f"🌡 Temperature : {temp} °C\n"
                 f"☁ Condition     : {weather}\n"
                 f"💧 Humidity     : {humidity}%\n"
                 f"🌬 Wind Speed   : {wind} m/s"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ===== UI SETUP =====
root = tk.Tk()
root.title("Weather Forecast App")
root.geometry("600x520")
root.configure(bg="#1e1e2f")

# ===== HEADER =====
tk.Label(
    root,
    text="🌦 Weather Forecast",
    font=("Segoe UI", 24, "bold"),
    bg="#1e1e2f",
    fg="white"
).pack(pady=20)

# ===== INPUT FRAME =====
input_frame = tk.Frame(root, bg="#1e1e2f")
input_frame.pack(pady=10)

city_entry = tk.Entry(
    input_frame,
    font=("Segoe UI", 16),
    width=22,
    justify="center"
)
city_entry.pack(ipady=8)

# ===== BUTTON =====
tk.Button(
    root,
    text="Get Weather",
    font=("Segoe UI", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    activebackground="#45a049",
    relief="flat",
    padx=20,
    pady=10,
    command=get_weather
).pack(pady=20)

# ===== RESULT CARD =====
card = tk.Frame(root, bg="#2a2a3d", bd=0)
card.pack(pady=10, ipadx=20, ipady=20)

result_label = tk.Label(
    card,
    text="Enter a city to see weather details",
    font=("Segoe UI", 15),
    bg="#2a2a3d",
    fg="white",
    justify="left"
)
result_label.pack()

root.mainloop()
