from app import db
from app.models.users import User


class UserRepository:
    @staticmethod
    def get_all():
        return User.query.all()

    @staticmethod
    def get_by_id(user_id: int):
        return User.query.filter_by(id=user_id).first()

    @staticmethod
    def get_by_username(username: str):
        return User.query.filter_by(username=username).first()

    @staticmethod
    def create(username: str, password: str):
        user = User(username=username, password=password)
        db.session.add(user)
        UserRepository.save()
        return user

    @staticmethod
    def delete(user):
        db.session.delete(user)
        UserRepository.save()

    @staticmethod
    def save():
        db.session.commit()
