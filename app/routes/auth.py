from flask import Blueprint, request
from app.models.users import User
from app.repository.user_repo import UserRepository
from app.repository.follow_repo import FollowRepository
from app.services.user_service import UserService
from app.utils.security import check_password, create_token
from app.utils.auth_required import auth_required

auth_bp = Blueprint("auth", __name__)

@auth_bp.post("/login")
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    user = User.query.filter_by(username=username).first()

    if not user:
        return {"error": "Пользователь не найден"}, 404

    if not check_password(password, user.password):
        return {"error": "Неверный логин/пароль"}, 401

    token = create_token(user.id)

    return {"status": "ok", "token": token}


@auth_bp.post("/register")
def register():
    data = request.get_json()
    user, error = UserService.create_user(
        data.get("username"),
        data.get("password")
    )

    if error == "username exists":
        return {"error": "username уже занято"}, 409

    return {"status": "created", "user": user.to_dict()}, 201


@auth_bp.get("/me")
@auth_required
def me(user_id):
    user = UserRepository.get_by_id(user_id)

    followers = FollowRepository.count_followers(user_id)
    following = FollowRepository.count_following(user_id)

    return {
        "id": user.id,
        "username": user.username,
        "followers": followers,
        "following": following,
    }
