from flask import Blueprint, request
from app.services.post_service import PostService
from app.utils.auth_required import auth_required


feed_bp = Blueprint("feed", __name__)


@feed_bp.get("/")
@auth_required
def posts_following(user_id):
    posts_following = PostService.get_feed(user_id)
    enriched = [
        PostService.enrich_post(p, user_id)
        for p in posts_following
    ]

    return {"posts_following": enriched}
