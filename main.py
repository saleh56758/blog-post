from flask import Flask, render_template
import random
import datetime
import requests
app = Flask(__name__)

@app.route("/")
def index():
    random_num=random.randint(1,40)
    year=datetime.datetime.now().year
    return render_template("index.html", num=random_num,current_year=year)
@app.route("/guess/<name>")
def namee(name):
 

    gender_url = f"https://api.genderize.io?name={name}"
    gender_data = requests.get(gender_url).json()
    gender = gender_data.get("gender", "Unknown")

    age_url = f"https://api.agify.io?name={name}"
    age_data = requests.get(age_url).json()
    age = age_data.get("age", "Unknown")

    return render_template("nameage.html", person_name=name, gender=gender, age=age)

@app.route("/blogs")
def blog():
    blog_api = "https://api.npoint.io/aab263b914fc82317a75"
    blog_data = requests.get(blog_api).json()

    return render_template("blog.html", blogs=blog_data)

if __name__ == "__main__":
    app.run(debug=True)
