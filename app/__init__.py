import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from .config import DevConfig, ProdConfig
from flask_wtf.csrf import CSRFProtect
from dotenv import load_dotenv

db = SQLAlchemy()
csrf = CSRFProtect()


def create_app():
    app = Flask(__name__)

    if os.environ.get("FLASK_ENV") == "production":
        app.config.from_object(ProdConfig)
    else:
        app.config.from_object(DevConfig)

    csrf.init_app(app)
    db.init_app(app)

    from .routes.auth import auth_bp
    from .routes.users import users_bp
    from .routes.posts import posts_bp
    from .routes.likes import likes_bp
    from .routes.comments import comments_bp
    from .routes.follows import follow_bp
    from .routes.feed import feed_bp
    from .routes.html import html_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(users_bp, url_prefix="/api/users")
    app.register_blueprint(posts_bp, url_prefix="/api/posts")
    app.register_blueprint(likes_bp, url_prefix="/api/posts")
    app.register_blueprint(comments_bp, url_prefix="/api")
    app.register_blueprint(follow_bp, url_prefix="/api/follow")
    app.register_blueprint(feed_bp, url_prefix="/api/feed")

    app.register_blueprint(html_bp)

    csrf.exempt(auth_bp)
    csrf.exempt(users_bp)
    csrf.exempt(posts_bp)
    csrf.exempt(likes_bp)
    csrf.exempt(comments_bp)
    csrf.exempt(follow_bp)
    csrf.exempt(feed_bp)

    return app
