from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

DB_USER=os.environ.get('DB_USER')
DB_PASS=os.environ.get('DB_PASS')
DB_NAME=os.environ.get('DB_NAME')
DB_HOST=os.environ.get('DB_HOST')
DB_PORT=os.environ.get('DB_PORT')

# SQLite configuration
app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"; 
# "sqlite:///ponies.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# Pony model
class Pony(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    color = db.Column(db.String(50))
    age = db.Column(db.Integer)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "color": self.color,
            "age": self.age
        }


# Create database tables
with app.app_context():
    db.create_all()

@app.route("/")
def accueil():
    return "Bienvenue sur le serveur My Little Pony"

@app.route("/ponies", methods=["GET"])
def list_ponies():
    ponies = Pony.query.all()
    return jsonify( ponies = [p.to_dict() for p in ponies] )

@app.route("/ponies", methods=["POST"])
def create_pony():
    """
    This method is simply for testing a proper DB connection. 
    Enables the creation of ponies.
    """
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Invalid JSON body"}), 400

    name = data.get("name")

    if not name:
        return jsonify({"error": "Pony name is required"}), 400

    pony = Pony(
        name=name,
        color=data.get("color"),
        age=data.get("age")
    )

    db.session.add(pony)
    db.session.commit()

    return jsonify({
        "message": "Pony successfully created!",
        "pony": pony.to_dict()
    }), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)