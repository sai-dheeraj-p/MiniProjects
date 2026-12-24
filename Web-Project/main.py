from flask import Flask,render_template,request
from weather import get_current_weather

app=Flask(__name__)
@app.route("/",methods=["GET","POST"])
def home():
    if request.method == "POST":
        city = request.form.get("city")
        weather_data = get_current_weather(city)
        if weather_data:
            return render_template("index.html", name=city, weather=weather_data)

        return render_template("index.html", name=city, error="City not found or weather service unavailable!")

    return render_template("index.html", name="", weather=None)

@app.route("/about")
def about():
    return "<h1>This is the about page</h1>"
@app.route("/user/<name>")
def user(name):
    return render_template("index.html",name=name)
if __name__ == "__main__":
    app.run()