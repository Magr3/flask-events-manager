from flask import Flask, jsonify
from extensions import db
from routes import bp
from models import Event
from datetime import date

app = Flask(__name__)
app.secret_key = "PROVA"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///events.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False # toujours mettre sur False

db.init_app(app) 
app.register_blueprint(bp)

@app.route('/api', methods=['GET'])
def api():
    today_str = date.today().isoformat()
    events = Event.query.filter(Event.proposed_date >= today_str).order_by(Event.proposed_date.asc()).limit(5).all()

    return jsonify([e.to_dict() for e in events])


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)