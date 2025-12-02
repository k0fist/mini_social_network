from flask import Blueprint
from app.services.follow_service import FollowService
from app.utils.auth_required import auth_required

follow_bp = Blueprint("follow", __name__)


@follow_bp.post("/<int:follower_user_id>")
@auth_required
def follow(user_id, follower_user_id):
    follow, error = FollowService.follow(user_id, follower_user_id)
    if error == "already":
        return {"error": "Уже подписан"}, 400
    if error == "self_follow":
        return {"error": "Нельзя подписаться на себя"}, 400
    return {"status": "ok"}


@follow_bp.delete("/<int:follower_user_id>")
@auth_required
def unfollow(user_id, follower_user_id):
    ok, error = FollowService.unfollow(user_id, follower_user_id)
    if error:
        return {"error": "Не подписан"}, 400
    return {"status": "ok"}


@follow_bp.get("/<int:follower_user_id>")
@auth_required
def all_followers(user_id, follower_user_id):
    followers = FollowService.get_followers(follower_user_id)
    return {"followers": [f.to_dict() for f in followers]}


@follow_bp.get("/me")
@auth_required
def all_following(user_id):
    following = FollowService.get_following(user_id)
    return {"following": [f.to_dict() for f in following]}
