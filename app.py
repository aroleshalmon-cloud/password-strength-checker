from flask import Flask, render_template, request, jsonify, redirect
from config import Config
from database.models import db, History, Setting
from analyzer.password_checker import analyze, COMMON

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
with app.app_context():
    db.create_all()

def setting():
    s = db.session.get(Setting, 1)
    if not s:
        s = Setting(id=1, save_history=True)
        db.session.add(s)
        db.session.commit()
    return s

@app.get("/")
def index():
    return render_template("index.html", common=sorted(COMMON))

@app.get("/about")
def about():
    return render_template("about.html")

@app.post("/analyze")  # optional API; the web page analyses in the browser
def analyze_route():
    data = request.get_json(silent=True) or {}
    try:
        return jsonify(analyze(str(data.get("password", ""))))
    except ValueError as e:
        return jsonify(error=str(e)), 400

@app.post("/history")
def save():
    d = request.get_json(silent=True) or {}
    if setting().save_history and d.get("rating") in ("Weak", "Medium", "Strong"):
        db.session.add(History(rating=d["rating"], score=int(d["score"]), length=int(d["length"])))
        db.session.commit()
    return "", 204

@app.get("/history")
def history():
    rows = History.query.order_by(History.id.desc()).limit(50).all()
    return render_template("history.html", rows=rows)

@app.route("/settings", methods=["GET", "POST"])
def settings():
    s = setting()
    if request.method == "POST":
        s.save_history = "save_history" in request.form
        db.session.commit()
        return redirect("/settings")
    return render_template("settings.html", s=s)

if __name__ == "__main__":
    app.run(port=5001)  # macOS AirPlay already uses port 5000
