from flask import Flask, render_template_string

app = Flask(__name__)

VERSION = "1.0"

MENU = [
    ("Garden Salad", "Fresh vegetables and lemon dressing", 8),
    ("Tomato Pasta", "Pasta with tomato and basil sauce", 12),
    ("Chicken Wrap", "Grilled chicken with crunchy vegetables", 10),
    ("Vegetable Soup", "Seasonal vegetables in a light broth", 7),
]

@app.get("/")
def home():
    app.logger.warning("Home page requested; version=%s", VERSION)
    return render_template_string("""
        <!doctype html>
        <html lang="en">
        <head>
            <meta charset="utf-8">
            <title>NCPL Restaurant Lab</title>
        </head>
        <body>
            <h1>NCPL Restaurant</h1>
            <p>Version {{ version }}</p>
            <ul>
            {% for name, description, price in menu %}
                <li>
                    <strong>{{ name }}</strong>:
                    {{ description }} — ${{ price }}
                </li>
            {% endfor %}
            </ul>
        </body>
        </html>
    """, version=VERSION, menu=MENU)

@app.get("/health")
def health():
    return {"status": "ok", "version": VERSION}
