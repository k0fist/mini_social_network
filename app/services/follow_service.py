from app.repository.follow_repo import FollowRepository


class FollowService:

    @staticmethod
    def follow(follower_id, following_id):
        if follower_id == following_id:
            return None, "self_follow"

        existing = FollowRepository.get_follow(follower_id, following_id)
        if existing:
            return None, "already"

        follow = FollowRepository.create(follower_id, following_id)
        return follow, None

    @staticmethod
    def unfollow(follower_id, following_id):
        follow = FollowRepository.get_follow(
            follower_id=follower_id,
            following_id=following_id
        )
        if not follow:
            return None, "not_found"

        FollowRepository.delete(follow)
        return True, None

    @staticmethod
    def get_followers(user_id):
        return FollowRepository.get_followers(user_id)

    @staticmethod
    def get_following(user_id):
        return FollowRepository.get_following(user_id)
