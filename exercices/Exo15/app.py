from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL # slide 98

app = Flask(__name__)
mysql = MySQL() # slide 99

# configuration du connecteur (slide 101)
app.config["MYSQL_DATABASE_HOST"] = "localhost"
app.config["MYSQL_DATABASE_PORT"] = 3306
app.config["MYSQL_DATABASE_USER"] = "root"
app.config["MYSQL_DATABASE_PASSWORD"] = "pass_root"
app.config["MYSQL_DATABASE_DB"] = "db_persons"

mysql.init_app(app) # slide 100


@app.route("/")
def index():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, prenom, points FROM person")
    data = cursor.fetchall() # liste de tuples (slide 103)
    cursor.close()

    return render_template("index.html", data=data)


@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")


@app.route("/addPerson", methods=["POST"])
def doAddPerson():
    nom = request.form["valNom"] # slide 108
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    conn = mysql.connect()  # slide 103
    cursor = conn.cursor()

   # max(id) donne le dernier id (TP7)
    cursor.execute("SELECT max(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    new_ID = max_ID + 1

    cursor.execute("INSERT INTO person VALUES(" + str(new_ID) + ", \"" + nom + "\", \"" + prenom + "\", " + points + ")")
    conn.commit() # slide 108
    cursor.close()

    return redirect("/formAdd")  # slide 108


@app.route("/formUpdate")
def formUpdate():
    return render_template("formUpdate.html")


@app.route("/updatePerson", methods=["POST"])
def doUpdatePerson():
    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE person set nom=\"" + nom + "\", prenom=\"" + prenom + "\", points=" + points + " WHERE id=" + id)
    conn.commit()
    cursor.close()

    return redirect("/formUpdate")


@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")


@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    id = request.form["valId"]

    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM person WHERE id=" + id)
    conn.commit()
    cursor.close()

    return redirect("/formDelete")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
