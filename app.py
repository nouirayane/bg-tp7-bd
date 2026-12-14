import json
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL  # slide 98

app = Flask(__name__)
mysql = MySQL()  # slide 99

# configuration du connecteur (slide 101)
app.config["MYSQL_DATABASE_HOST"] = "localhost"
app.config["MYSQL_DATABASE_PORT"] = 3306
app.config["MYSQL_DATABASE_USER"] = "root"
app.config["MYSQL_DATABASE_PASSWORD"] = "pass_root"
app.config["MYSQL_DATABASE_DB"] = "db_persons"

mysql.init_app(app)  # slide 100


@app.route("/")
def index():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, prenom, points FROM person")
    data = cursor.fetchall()  # slide 103
    cursor.close()

    lignes = len(data)
    total = 0
    for d in data:  # boucle (ch6 slide 38)
        total += d[3]

    return render_template("index.html", data=data, lignes=lignes, total=total)


@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")


@app.route("/addPerson", methods=["POST"])
def addPerson():
    nom = request.form["valNom"]  # slide 108
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    conn = mysql.connect()
    cursor = conn.cursor()

    cursor.execute("SELECT max(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    new_ID = max_ID + 1

    cursor.execute("INSERT INTO person VALUES(" + str(new_ID) + ", \"" + nom + "\", \"" + prenom + "\", " + points + ")")
    conn.commit()  # slide 108
    cursor.close()

    return redirect("/")


@app.route("/formUpdate")
def formUpdate():
    return render_template("formUpdate.html")


@app.route("/updatePerson", methods=["POST"])
def updatePerson():
    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE person set nom=\"" + nom + "\", prenom=\"" + prenom + "\", points=" + points + " WHERE id=" + id)
    conn.commit()
    cursor.close()

    return redirect("/")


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

    return redirect("/")


@app.route("/dataJson")
def dataJson():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, prenom, points FROM person")
    data = cursor.fetchall()
    cursor.close()

    persons = []
    total = 0
    for d in data:
        persons.append({"id": d[0], "nom": d[1], "prenom": d[2], "points": d[3]})  # ch6 slides 31-32
        total += d[3]

    resultat = {"data": persons, "lignes": len(persons), "points": total}
    return render_template("dataJson.html", donnees_json=json.dumps(resultat))  # ch6 slide 33


if __name__ == "__main__":
    app.run(debug=True, port=5000)
