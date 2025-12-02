from app import db
from app.models.posts import Post
from sqlalchemy.orm import joinedload


class PostRepository:
    @staticmethod
    def get_all():
        return Post.query.order_by(Post.created_at.desc()).all()

    @staticmethod
    def get_posts_by_users(users_id):
        return Post.query.filter(Post.user_id.in_(users_id)).order_by(Post.created_at.desc()).all()

    @staticmethod
    def get_by_id(post_id: int):
        return Post.query.filter_by(id=post_id).first()

    @staticmethod
    def create(user_id, text):
        post = Post(text=text, user_id=user_id)
        db.session.add(post)
        PostRepository.save()
        return post

    @staticmethod
    def delete(post):
        db.session.delete(post)
        PostRepository.save()

    @staticmethod
    def save():
        db.session.commit()

    @staticmethod
    def search(q, user_id, sort, limit, offset):
        query = Post.query.options(
            joinedload(Post.user),
            joinedload(Post.likes),
            joinedload(Post.comments)
        )

        if q:
            query = query.filter(Post.text.ilike(f"%{q}%"))

        if user_id:
            query = query.filter(Post.user_id == user_id)

        if sort == "likes":
            query = query.order_by(Post.likes_count.desc())
        elif sort == "popular":
            query = query.order_by(Post.comments_count.desc())
        else:
            query = query.order_by(Post.created_at.desc())

        if limit:
            query = query.limit(limit)
        if offset:
            query = query.offset(offset)

        return query.all()
