# My Movie Library with Flask

A personal movie review library built with Python and Flask, with title search and a dark theme. Reviews are stored in a CSV file, so no database is needed.

This is the dynamic version of [My Movie Library](https://github.com/Joaopedro01dev/My-Movie-Library), which was built with HTML and CSS only. The interface is in English, while the movie titles and reviews are in Portuguese.

## Features

- Browse all movies in a responsive grid with posters and star ratings
- Filter the list by title as you type
- Open a movie to see its watched date, rating and review
- Add new reviews through a form that saves them to `movies.csv`
- Switch between light and dark themes, with the choice saved in the browser

## Tech stack

- Python and Flask
- Jinja2 templates
- HTML, CSS and JavaScript
- CSV for storage

## Getting started

You need [Python 3.9+](https://www.python.org/downloads/) installed.

```bash
git clone https://github.com/Joaopedro01dev/My-Movie-Library-with-Flask.git
cd My-Movie-Library-with-Flask
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser. Movie posters are loaded from the web, so they need an internet connection.

The app runs in Flask's debug mode, which is meant for local use only.

## Routes

| Method | Route | Description |
|---|---|---|
| GET | `/` | Lists all movies |
| GET | `/movie/<id>` | Shows the details of a movie |
| GET | `/add-review` | Shows the new review form |
| POST | `/add-review` | Saves a new review |

## Project structure

```text
My-Movie-Library-with-Flask/
├── static/
│   ├── assets/images/
│   ├── css/style.css
│   └── app.js
├── templates/
│   ├── add-review.html
│   ├── index.html
│   ├── layout.html
│   └── movie-details.html
├── app.py
├── movies.csv
├── requirements.txt
├── LICENSE
└── README.md
```

## License

The code is released under the MIT License. See [LICENSE](LICENSE) for details. Movie posters belong to their respective owners and are not covered by this license.
