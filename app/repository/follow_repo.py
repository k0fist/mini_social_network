from app import db
from app.models.follows import Follow


class FollowRepository:
    @staticmethod
    def create(follower_id, following_id):
        follow = Follow(follower_id=follower_id, following_id=following_id)
        db.session.add(follow)
        FollowRepository.save()
        return follow

    @staticmethod
    def delete(follow):
        db.session.delete(follow)
        FollowRepository.save()

    @staticmethod
    def get_follow(follower_id, following_id):
        return Follow.query.filter_by(
            follower_id=follower_id,
            following_id=following_id
        ).first()

    @staticmethod
    def get_followers(user_id):
        return Follow.query.filter_by(following_id=user_id).all()

    @staticmethod
    def get_following(user_id):
        return Follow.query.filter_by(follower_id=user_id).all()

    @staticmethod
    def count_followers(user_id):
        return Follow.query.filter_by(following_id=user_id).count()

    @staticmethod
    def count_following(user_id):
        return Follow.query.filter_by(follower_id=user_id).count()

    @staticmethod
    def save():
        db.session.commit()
