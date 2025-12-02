from app import db
from datetime import datetime


class Follow(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    follower_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    following_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    follower = db.relationship("User", foreign_keys=[follower_id], backref="following")
    following = db.relationship("User", foreign_keys=[following_id], backref="followers")

    def to_dict(self):
        return {
            "id": self.id,
            "follower": {
                "id": self.follower.id,
                "username": self.follower.username
            },
            "following": {
                "id": self.following.id,
                "username": self.following.username
            },
            "created_at": self.created_at.isoformat()
        }
