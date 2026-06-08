from flask import render_template, request, redirect, url_for
from flask_login import login_user, logout_user

from blueprintapp.auth import bp_auth
from blueprintapp.auth.models import Usuario
from blueprintapp.app import bcrypt, db


@bp_auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "GET":
        return render_template("auth/login.html")

    username = request.form.get("username")
    password = request.form.get("password")

    usuario = Usuario.query.filter_by(
        username=username
    ).first()

    if usuario and bcrypt.check_password_hash(
        usuario.password,
        password
    ):

        login_user(usuario)

        return redirect(url_for("bp_core.index"))

    return render_template(
        "auth/login.html",
        error="Usuario o contraseña incorrectos"
    )


@bp_auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "GET":
        return render_template("auth/register.html")

    username = request.form.get("username")
    password = request.form.get("password")

    existe = Usuario.query.filter_by(
        username=username
    ).first()

    if existe:
        return render_template(
            "auth/register.html",
            error="El usuario ya existe"
        )

    password_hash = bcrypt.generate_password_hash(
        password
    ).decode("utf-8")

    usuario = Usuario(
        username=username,
        password=password_hash
    )

    db.session.add(usuario)
    db.session.commit()

    return redirect(url_for("auth.login"))


@bp_auth.route("/logout")
def logout():

    logout_user()

    return redirect(url_for("auth.login"))