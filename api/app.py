from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route("/")
def meals():
    url = "https://www.themealdb.com/api/json/v1/1/filter.php?a=Canadian"
    response = requests.get(url)
    data = response.json()

    meals = data.get("meals", [])

    return render_template("index.html", meals=meals)


if __name__ == "__main__":
    app.run(debug=True)
