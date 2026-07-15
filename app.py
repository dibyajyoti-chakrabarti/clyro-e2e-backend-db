import os

from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
    "DATABASE_URL", "postgresql://localhost/clyro_e2e"
)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev")

db = SQLAlchemy(app)


class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.Text, nullable=False)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/notes", methods=["GET", "POST"])
def notes():
    if request.method == "POST":
        note = Note(text=request.json.get("text", ""))
        db.session.add(note)
        db.session.commit()
        return jsonify({"id": note.id, "text": note.text}), 201
    return jsonify([{"id": n.id, "text": n.text} for n in Note.query.all()])


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
