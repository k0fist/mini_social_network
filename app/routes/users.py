from flask import Blueprint, request
from app.services.user_service import UserService
from app.utils.auth_required import auth_required


users_bp = Blueprint("users", __name__)


@users_bp.get("/")
@auth_required
def list_users(user_id):
    users = UserService.list_users()
    return {"users": [u.to_dict() for u in users]}


@users_bp.get("/<int:id>")
@auth_required
def get_user(id, user_id):
    user = UserService.get_user(id)
    if not user:
        return {"error": "Пользователь не найден"}, 404
    return {"user": user.to_dict()}


@users_bp.put("/<int:id>")
@auth_required
def edit_user(id, user_id):
    data = request.get_json()

    user, error = UserService.update_user(
        user_id,
        data.get("username"),
        data.get("password")
    )

    if error == "not found":
        return {"error": "Пользователь не найден"}, 404
    if error == "username exists":
        return {"error": "username уже используется"}, 409

    return {"status": "edited", "user": user.to_dict()}


@users_bp.delete("/<int:id>")
@auth_required
def delete_user(id, user_id):
    success, error = UserService.delete_user(user_id)

    if error == "not found":
        return {"error": "Пользователь не найден"}, 404

    return {"status": "deleted"}
