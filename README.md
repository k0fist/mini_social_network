# Mini Social Network (Flask + SQLAlchemy + Alembic)

backend-проект: мини-социальная сеть с регистрацией, логином, постами, лайками, комментариями, подписками и лентой.  
API + HTML интерфейс, защищённый CSRF. Архитектура — Blueprints + SQLAlchemy + Alembic.

---

## Стек технологий

- **Python 3.11**
- **Flask**
- **SQLAlchemy**
- **Alembic**
- **WTForms + CSRFProtect**
- **SQLite (по умолчанию)**
- **Requests**
- **Flask Blueprints**
- **Jinja2**

---

##  Установка и запуск

### 1. Клонировать проект

```bash
git clone https://github.com/your-username/mini_social_network.git
cd mini_social_network
```

### 2. Создать окружение
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows

### 3. Установить зависимости
pip install -r requirements.txt

### 4. Применить миграции
alembic upgrade head

### 5. Запуск
flask --app run.py run --debug


Сайт откроется здесь:

http://127.0.0.1:5000

### API эндпоинты
Возможности API интерфейс веб-приложения Mini Social Network: 
1. Получить JWT-токены для авторизации в API и возможного обновления токена (срок действия токена 1 день). Эндпоинты: 
  1.1. Для регистрация пользователя: POST api/auth/register
  1.2 Для вход пользователя: POST api/auth/login
2. Отправлять GET, POST, PUT, DELETE запросы к пользователям по эндпоинтам api/users/, api/users/{id}/, api/users/me/
3. Отправлять GET, POST, PUT, DELETE запросы к постам по эндпоинтам api/posts/, api/posts/{post_id}/
4. Отправлять GET, POST, PUT, DELETE запросы к комментариям по эндпоинтам api/comment/{int:comment_id}, api/posts/{post_id}/comment
5. Отправлять POST запросы к лайкам по эндпоинтам api/{int:post_id}/like
6. Отправлять GET запросы к подпискам по эндпоинтам api/follow
7. Отправлять GET запросы к ленте постов по эндпоинту api/feed/

### HTML-интерфейс

- /login
- /register
- /feed
- /post/<id>

HTML-роуты работают через backend-API (через requests).

### Безопасность

CSRFProtect

SECRET_KEY в конфигурации

Авторизация по токену

SQLAlchemy ORM