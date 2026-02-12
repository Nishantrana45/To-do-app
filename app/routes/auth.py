from flask import Blueprint, redirect, render_template, request, url_for, flash, session

auth_bp = Blueprint("auth", __name__)

USER_CREDENTIALS = {
    "username": "Admin",
    "password": "123"
}

@auth_bp.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == USER_CREDENTIALS["username"] and password == USER_CREDENTIALS["password"]:
            session["user"] = username
            flash("Login Successful")
            return redirect(url_for("tasks.view_task"))  
        else:
            flash("Invalid credentials")

    return render_template("login.html")

@auth_bp.route("/logout")  # Fixed: added .route
def logout():
    session.pop("user", None)
    flash("Logged out successfully")  # More descriptive message
    return redirect(url_for("auth.login"))

