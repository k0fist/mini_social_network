from flask import Blueprint, render_template, request, redirect, session
import requests
from app.utils.login_required import login_required


html_bp = Blueprint("html", __name__)
API_URL = "http://127.0.0.1:5000/api"


@html_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        res = requests.post(f"{API_URL}/auth/register", json={
            "username": username,
            "password": password
        })

        if res.status_code == 201:
            return redirect("/login")

        return render_template("register.html", error="Логин занят")

    return render_template("register.html")


@html_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        res = requests.post(f"{API_URL}/auth/login", json={
            "username": username,
            "password": password
        })

        if res.status_code != 200:
            return render_template("login.html", error="Неверные данные")

        token = res.json()["token"]
        session["token"] = token

        return redirect("/feed")

    return render_template("login.html")



@html_bp.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@html_bp.route("/feed")
@login_required
def feed():
    token = session["token"]

    res = requests.get(f"{API_URL}/feed/", headers={
        "Authorization": token
    })
    posts = res.json().get("posts_following", [])

    return render_template("feed.html", posts=posts)



@html_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_post():
    token = session["token"]

    if request.method == "POST":
        text = request.form["text"]

        requests.post(f"{API_URL}/posts/", json={
            "text": text
        }, headers={"Authorization": token})

        return redirect("/feed")

    return render_template("create_post.html")


@html_bp.route("/post/<int:post_id>", methods=["GET", "POST"])
@login_required
def post_detail(post_id):
    token = session["token"]

    if request.method == "POST":
        text = request.form["text"]
        requests.post(
            f"{API_URL}/posts/{post_id}/comment",
            json={"text": text},
            headers={"Authorization": token}
        )
        return redirect(f"/post/{post_id}")
    post = requests.get(f"{API_URL}/posts/{post_id}",headers={"Authorization": token}).json()["post"]

    comments = requests.get(f"{API_URL}/posts/{post_id}/comment",headers={"Authorization": token}).json()["comments"]

    return render_template("post_detail.html", post=post, comments=comments)


@html_bp.route("/profile")
@login_required
def profile():
    token = session["token"]
    me = requests.get(f"{API_URL}/auth/me", headers={
        "Authorization": token
    }).json()
    posts = requests.get(f"{API_URL}/posts?user_id={me['id']}",headers={"Authorization": token}).json()["posts"]

    return render_template("profile.html", user=me, posts=posts)


@html_bp.post("/like/<int:post_id>")
@login_required
def toggle_like(post_id):
    token = session["token"]

    requests.post(
        f"{API_URL}/posts/{post_id}/like",
        headers={"Authorization": token}
    )

    return redirect("/feed") 
