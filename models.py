from extensions import db
from datetime import datetime

class Event(db.Model):
    __tablename__ = 'events'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    event_type = db.Column(db.String(50), nullable=False)
    proposed_date = db.Column(db.String(10), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    submission_date = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"Event(id={self.id}, title='{self.title}', type='{self.event_type}', date='{self.proposed_date}', location='{self.location}', submitted={self.submission_date.date()})"

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'event_type': self.event_type,
            'proposed_date': self.proposed_date,
            'location': self.location,
            'description': self.description,
            'submission_date': self.submission_date.isoformat()
        }
