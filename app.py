
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

app = Flask(__name__)

@app.route("/", methods=["POST","GET"])
def main():
    errors = None
    weather_data = None
    city = 'Nurma'

    if request.method == 'POST':
        city = request.form.get("city", "Nurma")

    if city:
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            weather_data = {'city': city,
                            'temperature': data['main']['temp'],
                            'feels_like': data['main']['feels_like'],
                            'humidity': data['main']['humidity'],
                            'description': data['weather'][0]['description'].capitalize(),
                            'icon': data['weather'][0]['icon'],
                            'wind_speed': data['wind']['speed']
                            }
            return render_template('main.html', weather = weather_data, errors = errors )
        except:
            return render_template("errors.html")






if __name__ == "__main__":
    app.run(debug=True)
