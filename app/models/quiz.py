from ..extensions import db
from datetime import datetime, timezone

class Questions(db.Model):
        id = db.Column(db.Integer, primary_key = True)
        q_text = db.Column(db.String(256), nullable = False)
        answer = db.Column(db.Boolean, nullable = False)
        catagory = db.Column(db.String(128), nullable=False)
        active = db.Column(db.Boolean, nullable = False)

class Results(db.Model):
        id = db.Column(db.Integer, primary_key = True)
        user_id = db.Column(db.Integer, db.ForeignKey("users.id"))
        score = db.Column(db.Integer, nullable = False)
        created_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False) 