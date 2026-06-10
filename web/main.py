from flask import Flask, render_template, request, redirect, session, url_for, send_from_directory, jsonify
from flask_wtf import CSRFProtect
from authentification.AuthenticateUser import authenticate_user
import secrets

from database import DatabaseConnector
from flask import jsonify
# 🧠 custom template folder
app = Flask(__name__, template_folder="html")

# 🔐 required for sessions + CSRF
app.secret_key = secrets.token_hex(32)

csrf = CSRFProtect(app)


def flask_run():
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    # ⚠️ local dev only (set True in production with HTTPS)
    app.config["SESSION_COOKIE_SECURE"] = False

    app.run(debug=True)


# ---------------- ROUTES ----------------

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/login", methods=["GET"])
def login():
    return render_template(
        "login.html"
    )
@app.route("/auth", methods=["POST"])
def auth():
    username = request.form.get("username")
    password = request.form.get("password")

    user = authenticate_user(username, password)

    if user:
        # 🔥 destroy old session completely
        session.clear()

        # 🔥 create fresh session
        session["user"] = username
        return redirect("/dashboard")
    return redirect(url_for("login"))


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template(
        "authenticated/dashboard.html",
        user=session["user"]
    )


@app.route("/machines")
def machines():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template(
        "authenticated/machines.html",
        user=session["user"]
    )


@app.route("/inventory")
def inventory():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template(
        "authenticated/inventory.html",
        user=session["user"]
    )


@app.route("/maintenance")
def maintenance():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template(
        "authenticated/sub-dashboard/maschines/maintenance.html",
        user=session["user"]
    )


@app.route("/settings")
def settings():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template(
        "authenticated/sub-dashboard/system/settings.html",
        user=session["user"]
    )
@app.route("/audit")
def audit():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template(
        "authenticated/sub-dashboard/system/audit.html",
        user=session["user"]
    )









@app.route("/api/machines")
def get_machines():
    printers = DatabaseConnector.databaseConnect() \
        .get_database("MES-Lite_DEV") \
        .get_collection("printers") \
        .find({})

    machines = []

    for printer in printers:
        print(printer)
        printer["_id"] = str(printer["_id"])  # IMPORTANT FIX
        machines.append(printer)

    return jsonify(DatabaseConnector.mongo_sanitize(machines))


# static assets (images, CSS, etc.)
@app.route("/assets/<path:path>")
def assets(path):
    return send_from_directory('assets',path)


# entry point
if __name__ == "__main__":
    flask_run()