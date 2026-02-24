# Gestionnaire-devenement
A lightweight Flask app to centralize internal event ideas. Browse, add, and delete events easily, with a REST API exposing the last 5 upcoming events.

**Features**
- View list of all proposed events
- Add new events through HTML form with validation
- Delete individual events
- REST API endpoint returning next 5 upcoming events in JSON

**Project Structure**
```
├── app.py              # Application factory and blueprints
├── models.py           # SQLAlchemy Event model
├── routes.py           # Main application routes
├── extensions.py       # Flask-SQLAlchemy configuration
├── requirements.txt    # Python dependencies
├── templates/          # Jinja2 HTML templates
├── static/css/         # CSS stylesheets
└── events.db           # SQLite database
 ```

**Technical Stack**
- Backend: Flask (Python)
- Database: SQLite
- ORM: SQLAlchemy
- Templates: Jinja2- 
- Frontend: HTML/CSS

Developed by Zaid for technical evaluation (2026)
