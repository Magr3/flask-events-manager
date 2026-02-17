from extensions import db 
from datetime import datetime
                              
class Event(db.Model):  # Event table
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    event_type = db.Column(db.String(50), nullable=False)
    proposed_date = db.Column(db.Date, nullable=False)
    location = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    submission_date = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return (f"Evenement(id={self.id}, titre='{self.titre}', ""type='{self.type_evenement}', date={self.date_proposee}, ""lieu='{self.lieu}', soumis={self.date_soumission.date()})")

    def to_dict(self):
        return {
            'id': self.id,
            'titre': self.titre,
            'type_evenement': self.type_evenement,
            'date_proposee': self.date_proposee.isoformat(),
            'lieu': self.lieu,
            'description': self.description,
            'date_soumission': self.date_soumission.isoformat()
        }