from flask import Blueprint, request
from app.services.post_service import PostService
from app.utils.auth_required import auth_required


posts_bp = Blueprint("posts", __name__)


@posts_bp.post("/")
@auth_required
def create_post(user_id):
    data = request.get_json()
    text = data.get("text")

    if not text:
        return {"error": "текст обязателен"}, 400

    post = PostService.create_post(user_id, text)
    return {"post": post}, 201


@posts_bp.get("/")
@auth_required
def list_posts(user_id):
    q = request.args.get("q")
    user_id = request.args.get("user_id")
    sort = request.args.get("sort")
    limit = request.args.get("limit", type=int)
    offset = request.args.get("offset", type=int)

    posts = PostService.search_posts(q, user_id, sort, limit, offset)
    return {"posts": [p.to_dict() for p in posts]}


@posts_bp.get("/<int:post_id>")
@auth_required
def get_post(user_id, post_id):
    post = PostService.get_post(post_id)
    if not post:
        return {"error": "Пост не найден"}, 404
    return {"post": post.to_dict()}


@posts_bp.put("/<int:post_id>")
@auth_required
def edit_post(post_id, user_id):
    data = request.get_json()

    post, error = PostService.update_post(
        post_id,
        data.get("text")
    )

    if error == "not found":
        return {"error": "Пост не найден"}, 404
    if error == "text exists":
        return {"error": "text уже используется"}, 409
    if error == "forbidden":
        return {"error": "Нельзя изменить чужой пост"}, 403

    return {"status": "edited", "post": post.to_dict()}


@posts_bp.delete("/<int:post_id>")
@auth_required
def delete_post(post_id, user_id):
    success, error = PostService.delete_post(post_id, user_id)

    if error == "not_found":
        return {"error": "Пост не найден"}, 404
    if error == "forbidden":
        return {"error": "Нельзя удалить чужой пост"}, 403

    return {"status": "deleted"}
