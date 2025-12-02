from app import db
from app.models.comments import Comment


class CommentRepository:
    @staticmethod
    def get_by_post(post_id):
        return Comment.query.filter_by(post_id=post_id).order_by(Comment.created_at).all()

    @staticmethod
    def get_by_id(comment_id):
        return Comment.query.get(comment_id)

    @staticmethod
    def get_comment(user_id, post_id):
        return Comment.query.filter_by(user_id=user_id, post_id=post_id).first()

    @staticmethod
    def create(user_id, post_id, text):
        comment = Comment(user_id=user_id, post_id=post_id, text=text)
        db.session.add(comment)
        CommentRepository.save()
        return comment

    @staticmethod
    def delete(comment_id):
        db.session.delete(comment_id)
        CommentRepository.save()

    @staticmethod
    def save():
        db.session.commit()
