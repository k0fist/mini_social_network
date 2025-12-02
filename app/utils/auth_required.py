from functools import wraps
from flask import request, jsonify
from app.utils.security import decode_token

def auth_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get("Authorization")

        if not token:
            return {"error": "Необходим токен"}, 401

        try:
            decoded = decode_token(token)
        except Exception:
            return {"error": "Не верный токен"}, 401

        # Добавим user_id в kwargs, чтобы использовать в роуте
        return f(*args, user_id=decoded["user_id"], **kwargs)

    return decorated
