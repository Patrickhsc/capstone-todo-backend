from flask_sqlalchemy import SQLAlchemy
import datetime

# Initialize SQLAlchemy. It will be connected to the Flask app later.
db = SQLAlchemy()

class Todo(db.Model):
    # Define the table name
    __tablename__ = 'todos'

    # Define columns
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=True)
    is_completed = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow, nullable=False)

    def to_dict(self):
        """Serializes the model object into a dictionary."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'is_completed': self.is_completed,
            'created_at': self.created_at.isoformat() + 'Z' # ISO 8601 format
        }