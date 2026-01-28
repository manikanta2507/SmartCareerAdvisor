from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
import pickle, database

app = Flask(__name__)
app.secret_key = "career-secret"

database.create_tables()

saved = pickle.load(open("model/career_model.pkl","rb"))
model = saved["model"]
edu = saved["edu"]
interest = saved["interest"]
career = saved["career"]

@app.route("/")
def root():
    return redirect("/login")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/do_login", methods=["POST"])
def do_login():
    u = request.form["username"]
    p = request.form["password"]

    user = database.get_user(u)
    if not user or not check_password_hash(user["password"], p):
        return "Invalid Login"

    session["user"] = u
    session["role"] = user["role"]
    return redirect("/admin" if user["role"]=="admin" else "/home")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/do_register", methods=["POST"])
def do_register():
    if request.form["password"] != request.form["confirm_password"]:
        return "Passwords mismatch"

    database.add_user(
        request.form["username"],
        generate_password_hash(request.form["password"]),
        request.form["email"],
        request.form["mobile"]
    )
    return redirect("/login")

@app.route("/home")
def home():
    return render_template("index.html", user=session.get("user"))

@app.route("/predict", methods=["POST"])
def predict() -> str:
    f = request.form
    row: list[list[int | float]] = [[
        edu.transform([f["education"]])[0],
        1 if f["python"]=="Yes" else 0,
        1 if f["sql"]=="Yes" else 0,
        1 if f["java"]=="Yes" else 0,
        1 if f["azure"]=="Yes" else 0,
        1 if f["ml"]=="Yes" else 0,
        interest.transform([f["interest"]])[0]
    ]]
    res = career.inverse_transform(model.predict(row))[0]

    session["profile"] = {**f, "career": res, "extra_skills": []}
    return render_template("index.html", user=session["user"], result=res)

@app.route("/profile")
def profile():
    u = database.get_user(session["user"])
    if u is not None:
        return render_template("profile.html", **u, profile=session.get("profile"))
    return redirect("/login")

@app.route("/update_profile", methods=["POST"])
def update_profile():
    database.update_profile(
        session["user"],
        request.form["email"],
        request.form["mobile"],
        request.form.get("dob",""),
        request.form.get("gender","")
    )
    return redirect("/profile")

@app.route("/add_skill", methods=["POST"])
def add_skill():
    session["profile"]["extra_skills"].append(request.form["skill"])
    return redirect("/profile")

@app.route("/admin")
def admin():
    return render_template("admin.html",
        users=database.get_all_users(),
        user_count=len(database.get_all_users())
    )

@app.route("/delete_user/<u>", methods=["POST"])
def delete_user(u: str):
    if u!="admin":
        database.delete_user(u)
    return redirect("/admin")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)