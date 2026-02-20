from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///team_shoutouts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ------------------ Database Model ------------------

db = SQLAlchemy(app)

class Shoutout(db.Model):
    __tablename__ = "shoutouts"

    id = db.Column(db.Integer, primary_key=True)
    sender = db.Column(db.String(100), nullable=False)
    receiver = db.Column(db.String(100), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# ------------------ Create Tables ------------------

with app.app_context():
    db.create_all()

# ------------------ Routes ------------------

@app.route('/')
def index():
    return jsonify({"message": "Team shoutouts API running"}), 200

@app.route('/api/shoutouts', methods=['GET'])
def get_all_shoutouts():
    shoutouts = Shoutout.query.order_by(Shoutout.created_at.desc()).all()
    result = [{
        "id": s.id,
        "sender": s.sender,
        "receiver": s.receiver,
        "message": s.message,
        "date": s.created_at.strftime("%Y-%m-%d")
    } for s in shoutouts]
    return jsonify(result), 200

@app.route('/api/shoutouts', methods=['POST'])
def create_shoutout():
    data = request.get_json()
    if not data or not all(k in data for k in ("sender", "receiver", "message")):
        return jsonify({"error": "Missing required fields"}), 400
    new_shoutout = Shoutout(
        sender=data["sender"],
        receiver=data["receiver"],
        message=data["message"]
    )
    db.session.add(new_shoutout)
    db.session.commit()
    return jsonify({"message": "Shoutout added successfully"}), 201

# ------------------ Run Server ------------------

if __name__ == '__main__':
    app.run(debug=True, port=5000, use_reloader=False)