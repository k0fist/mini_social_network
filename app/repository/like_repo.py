from app import db
from app.models.likes import Like


class LikeRepository:
    @staticmethod
    def get_like(user_id, post_id):
        return Like.query.filter_by(user_id=user_id, post_id=post_id).first()

    @staticmethod
    def like(user_id, post_id):
        like = Like(user_id=user_id, post_id=post_id)
        db.session.add(like)
        LikeRepository.save()
        return like

    @staticmethod
    def unlike(like):
        db.session.delete(like)
        LikeRepository.save()

    @staticmethod
    def is_liked(user_id, post_id):
        return Like.query.filter_by(user_id=user_id, post_id=post_id).first()

    @staticmethod
    def save():
        db.session.commit()
