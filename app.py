import csv
from datetime import date
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

MOVIES_FILE = Path(__file__).parent / "movies.csv"


def load_movies():
    with open(MOVIES_FILE, mode="r", encoding="utf-8", newline="") as csv_file:
        return list(csv.DictReader(csv_file))


@app.get("/")
def index():
    return render_template("index.html", movies=load_movies())


@app.get("/movie/<int:movie_id>")
def movie_details(movie_id):
    for movie in load_movies():
        if int(movie["id"]) == movie_id:
            return render_template("movie-details.html", movie=movie)

    return "Movie not found!", 404


@app.get("/add-review")
def show_add_form():
    return render_template("add-review.html")


@app.post("/add-review")
def add_review():
    form = request.form

    if not all(form.get(field, "").strip() for field in ("title", "image_url")):
        return "Please fill in all required fields.", 400

    if form.get("rating") not in ("1", "2", "3", "4", "5"):
        return "The rating must be between 1 and 5 stars.", 400

    try:
        watched_date = date.fromisoformat(form.get("watched_date", ""))
    except ValueError:
        return "Please enter a valid watched date.", 400

    next_id = max((int(movie["id"]) for movie in load_movies()), default=0) + 1

    # Without a line break at the end of the file, the new row would be
    # joined to the last one.
    needs_line_break = not MOVIES_FILE.read_bytes().endswith(b"\n")

    with open(MOVIES_FILE, mode="a", encoding="utf-8", newline="") as csv_file:
        if needs_line_break:
            csv_file.write("\n")

        csv.writer(csv_file).writerow([
            next_id,
            form["title"].strip(),
            form["image_url"].strip(),
            form["rating"],
            watched_date.isoformat(),
            form.get("review", "").strip(),
        ])

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
