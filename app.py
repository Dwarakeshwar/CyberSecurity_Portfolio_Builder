from flask import Flask, render_template, request, redirect, session, send_file
import sqlite3, os, bcrypt, zipfile

app = Flask(name)
app.secret_key = "secret"

DB = "database.db"

# ---------- DB ----------
def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS reports(id INTEGER PRIMARY KEY, title TEXT, content TEXT, user TEXT)")

    conn.commit()
    conn.close()

init_db()

# ---------- HOME ----------
@app.route("/")
def index():
    return render_template("index.html")

# ---------- REGISTER ----------
@app.route("/register", methods=["POST"])
def register():
    u = request.form["username"]
    p = bcrypt.hashpw(request.form["password"].encode(), bcrypt.gensalt())

    conn = sqlite3.connect(DB)
    conn.execute("INSERT INTO users(username,password) VALUES(?,?)",(u,p))
    conn.commit()
    conn.close()

    return redirect("/")

# ---------- LOGIN ----------
@app.route("/login", methods=["POST"])
def login():
    u = request.form["username"]
    p = request.form["password"].encode()

    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT password FROM users WHERE username=?", (u,))
    data = cur.fetchone()
    conn.close()

    if data and bcrypt.checkpw(p, data[0]):
        session["user"] = u
        return redirect("/dashboard")

    return "Invalid login"

# ---------- DASHBOARD ----------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")

    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT * FROM reports WHERE user=?", (session["user"],))
    reports = cur.fetchall()
    conn.close()

    return render_template("dashboard.html", reports=reports)

# ---------- SUBMIT ----------
@app.route("/submit", methods=["POST"])
def submit():
    title = request.form["title"]
    content = request.form["content"]

    file = request.files.get("file")
    if file and file.filename:
        content = file.read().decode()

    conn = sqlite3.connect(DB)
    conn.execute("INSERT INTO reports(title,content,user) VALUES(?,?,?)",
                 (title, content, session["user"]))
    conn.commit()
    conn.close()

    generate_markdown(title, content)

    return redirect("/dashboard")

# ---------- MARKDOWN ----------
def generate_markdown(title, content):
    os.makedirs("portfolio", exist_ok=True)

    filename = title.replace(" ", "_") + ".md"

    with open(f"portfolio/{filename}", "w") as f:
        f.write(f"# {title}\n\n{content}")

# ---------- DOWNLOAD ----------
@app.route("/download")
def download():
    zip_path = "portfolio.zip"

    with zipfile.ZipFile(zip_path, 'w') as z:
        for file in os.listdir("portfolio"):
            z.write(f"portfolio/{file}")

    return send_file(zip_path, as_attachment=True)

# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if name == "main":
    app.run(debug=True)