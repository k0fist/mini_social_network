from app.repository.post_repo import PostRepository
from app.repository.follow_repo import FollowRepository
from app.repository.like_repo import LikeRepository


class PostService:

    @staticmethod
    def create_post(user_id, text):
        post = PostRepository.create(user_id, text)
        return post.to_dict()

    @staticmethod
    def list_posts():
        return PostRepository.get_all()

    @staticmethod
    def get_feed(user_id):
        follow = FollowRepository.get_following(user_id)
        following_users = [f.following_id for f in follow]

        if not following_users:
            return []

        posts = PostRepository.get_posts_by_users(following_users)

        return posts

    @staticmethod
    def search_posts(q, user_id, sort, limit, offset):
        return PostRepository.search(q, user_id, sort, limit, offset)

    @staticmethod
    def enrich_post(post, current_user_id):
        liked = LikeRepository.is_liked(current_user_id, post.id)
        data = post.to_dict()
        data["liked_by_me"] = bool(liked)
        return data

    @staticmethod
    def get_post(post_id):
        return PostRepository.get_by_id(post_id)

    @staticmethod
    def update_post(post_id, text, current_user_id):
        post = PostRepository.get_by_id(post_id)
        if not post:
            return None, "Не найдено"
        if post.user_id != current_user_id:
            return None, "forbidden"

        if text and text != post.text:
            existing = PostRepository.get_by_id(post_id)
            if existing:
                return None, "пост не найден"
            post.text = text

        PostRepository.save()
        return post, None

    @staticmethod
    def delete_post(post_id, current_user_id):
        post = PostRepository.get_by_id(post_id)
        if not post:
            return None, "Не найдено"

        if post.user_id != current_user_id:
            return None, "forbidden"

        PostRepository.delete(post)
        return True, None
