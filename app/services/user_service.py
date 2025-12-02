from app.repository.user_repo import UserRepository
from app.utils.security import hash_password


class UserService:

    @staticmethod
    def create_user(username, password):
        existing = UserRepository.get_by_username(username)
        if existing:
            return None, "Пользователь не найден"

        hashed = hash_password(password)
        user = UserRepository.create(username, hashed)
        return user, None

    @staticmethod
    def list_users():
        return UserRepository.get_all()

    @staticmethod
    def get_user(user_id):
        return UserRepository.get_by_id(user_id)

    @staticmethod
    def update_user(user_id, username=None, password=None):
        user = UserRepository.get_by_id(user_id)
        if not user:
            return None, "Не найдено"

        if username and username != user.username:
            existing = UserRepository.get_by_username(username)
            if existing:
                return None, "username не найдено"
            user.username = username

        if password:
            user.password = hash_password(password)

        UserRepository.save()
        return user, None

    @staticmethod
    def delete_user(user_id):
        user = UserRepository.get_by_id(user_id)
        if not user:
            return None, "Не найдено"

        UserRepository.delete(user)
        return True, None
