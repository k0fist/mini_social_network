from flask import Blueprint, request
from app.services.comment_service import CommentService
from app.utils.auth_required import auth_required


comments_bp = Blueprint("comments", __name__)


@comments_bp.post("/posts/<int:post_id>/comment")
@auth_required
def create_comment(user_id, post_id):
    data = request.get_json()
    text = data.get("text")

    if not text:
        return {"error": "текст обязателен"}, 400

    comment = CommentService.create_comment(user_id, post_id, text)
    return {"comment": comment}, 201


@comments_bp.get("/posts/<int:post_id>/comment")
@auth_required
def list_comments(user_id, post_id):
    comments = CommentService.list_comment(post_id)
    return {"comments": [c.to_dict() for c in comments]}


@comments_bp.put("/comment/<int:comment_id>")
@auth_required
def edit_comment(user_id, comment_id):
    data = request.get_json()

    comment, error = CommentService.update_comment(
        user_id,
        comment_id,
        data.get("text")
    )

    if error == "not found":
        return {"error": "Комментарий не найден"}, 404
    if error == "text exists":
        return {"error": "text уже используется"}, 409
    if error == "forbidden":
        return {"error": "Нельзя изменить чужой комментарий"}, 403
    return {"status": "edited", "comment": comment.to_dict()}


@comments_bp.delete("/comment/<int:comment_id>")
@auth_required
def delete_comment(user_id, comment_id):
    success, error = CommentService.delete_comment(user_id, comment_id)

    if error == "not found":
        return {"error": "Комментарий не найден"}, 404
    if error == "forbidden":
        return {"error": "Нельзя удалить чужой комментарий"}, 403
    return {"status": "deleted"}
