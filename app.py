import flask
import os
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from scripts.Cafeterias import Cafeterias
from scripts.extentions import db, migrate

load_dotenv()
app = flask.Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate.init_app(app, db)

@app.route("/")
def index():
    cafeterias = Cafeterias.query.all()
    return flask.render_template("index.html", cafeterias=cafeterias)

@app.route("/add_cafeteria", methods=["GET", "POST"])
def add_cafeteria():
    if flask.request.method == "GET":
        return flask.render_template("add_cafeteria.html")
    elif flask.request.method == "POST":
        name = flask.request.form.get("name")
        address = flask.request.form.get("address")
        description = flask.request.form.get("description")
        tags = flask.request.form.get("tags")
        image = flask.request.form.get("image")
        wifi_speed = flask.request.form.get("wifi_speed")

        if not name or not address or not description:
            return "Name, address and description are required", 400

        new_cafeteria = Cafeterias(
            name=name,
            address=address,
            description=description,
            tags=tags,
            image=image,
            wifi_speed=int(wifi_speed) if wifi_speed else None
        )
        db.session.add(new_cafeteria)
        db.session.commit()
        return flask.redirect("/")
    else:
        return "Method not allowed", 405

@app.route("/cafeteria/<int:cafe_id>")
def cafeteria_detail(cafe_id):
    cafe = Cafeterias.query.get_or_404(cafe_id)
    return flask.render_template("cafeteria.html", cafe=cafe)

if __name__ == "__main__":
    app.run(debug=True)