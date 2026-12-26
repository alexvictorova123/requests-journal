"""Журнал заявок на обслуживание техники."""
import os

from flask import Flask, render_template

import db
import entries
import form

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-key")
app.teardown_appcontext(db.close)
app.register_blueprint(form.bp)
app.register_blueprint(entries.bp)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/health")
def health():
    db.connect().execute("SELECT 1")
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True, port=5000)
