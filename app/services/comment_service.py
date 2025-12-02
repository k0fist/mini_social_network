from app.repository.comment_repo import CommentRepository


class CommentService:

    @staticmethod
    def create_comment(user_id, post_id, text):
        comment = CommentRepository.create(user_id, post_id, text)
        return comment.to_dict()

    @staticmethod
    def list_comment(post_id):
        return CommentRepository.get_by_post(post_id)

    @staticmethod
    def update_comment(user_id, comment_id, text):
        comment = CommentRepository.get_by_id(comment_id)
        if not comment:
            return None, "Не найдено"
        if comment.user_id != user_id:
            return None, "forbidden"
        if text and text != comment.text:
            existing = CommentRepository.get_by_id(comment_id)
            if existing:
                return None, "комментарий не найден"
            comment.text = text

        CommentRepository.save()
        return comment, None

    @staticmethod
    def delete_comment(user_id, comment_id):
        comment = CommentRepository.get_by_id(comment_id)
        if not comment:
            return None, "Не найдено"
        if comment.user_id != user_id:
            return None, "forbidden"
        CommentRepository.delete(comment)
        return True, None
