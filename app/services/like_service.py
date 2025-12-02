from app.repository.like_repo import LikeRepository


class LikeService:

    @staticmethod
    def toggle_like(user_id, post_id):
        existing = LikeRepository.is_liked(user_id, post_id)

        if existing:
            LikeRepository.unlike(existing)
            return False

        LikeRepository.like(user_id, post_id)
        return True
