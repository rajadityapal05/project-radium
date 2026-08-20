from flask import Flask, render_template, request
from blog_generator import generate_blog

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    blog = None

    if request.method == "POST":
        topic = request.form.get("topic", "")
        description = request.form.get("description", "")
        audience = request.form.get("audience", "")
        style = request.form.get("style", "")

        blog = generate_blog(
            topic,
            description,
            audience,
            style
        )

    return render_template("index.html", blog=blog)


if __name__ == "__main__":
    app.run(debug=True)