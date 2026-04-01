from flask import Flask, render_template, request

app = Flask(__name__)

trails = [
    {"name": "Triund Trek", "location": "Himachal Pradesh", "desc": "Easy trek with mountain views"},
    {"name": "Kedarkantha Trek", "location": "Uttarakhand", "desc": "Famous snow trek"},
    {"name": "Valley of Flowers", "location": "Uttarakhand", "desc": "Beautiful flowers valley"},
    {"name": "Hampta Pass", "location": "Himachal Pradesh", "desc": "Adventure trek"}
]

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        query = request.form.get("search", "").lower()
        filtered = [t for t in trails if query in t["name"].lower()]
    else:
        filtered = trails

    return render_template("index.html", trails=filtered)

if __name__ == "__main__":
    app.run(debug=True)
    if __name__ == "__main__":
        app.run()
        