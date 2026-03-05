from scripts.extentions import db
from datetime import datetime, timezone

class Cafeterias(db.Model):
    __tablename__ = 'cafeterias' 

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    address = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    tags = db.Column(db.String(200), nullable=True)
    image = db.Column(db.String(200), nullable=True)
    wifi_speed = db.Column(db.Integer, nullable=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f"<Cafeteria {self.name}>"