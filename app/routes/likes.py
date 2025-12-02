from flask import Blueprint, request
from app.services.like_service import LikeService
from app.utils.auth_required import auth_required


likes_bp = Blueprint("likes", __name__)


@likes_bp.post("/<int:post_id>/like")
@auth_required
def like_post(user_id, post_id):
    liked = LikeService.toggle_like(user_id, post_id)
    return {"liked": liked}
