from flask import Flask
from extensions import db
from routes import bp

app = Flask(__name__)
app.secret_key = "PROVA"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///events.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False # toujours mettre sur False

db.init_app(app) 
app.register_blueprint(bp)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)