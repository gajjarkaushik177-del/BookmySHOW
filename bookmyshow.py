
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.secret_key = "supersecretkey"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///movies.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)
class Movie(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    desc = db.Column(db.String(300))
    price = db.Column(db.Integer, nullable=False)
    available_seats = db.Column(db.Integer, nullable=False)
    image = db.Column(db.String(100))
class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    movie_id = db.Column(db.Integer, db.ForeignKey("movie.id"), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    seats = db.Column(db.Integer, nullable=False)
    total_price = db.Column(db.Integer, nullable=False)
    movie = db.relationship("Movie", backref=db.backref("bookings", lazy=True))
@app.route("/")
def home():
    movies = Movie.query.all()
    return render_template("home.html", movies=movies)
@app.route("/book/<int:movie_id>", methods=["GET", "POST"])
def book(movie_id):
    movie = Movie.query.get_or_404(movie_id)
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        seats_str = request.form.get("seats", "1").strip()
        if not name:
            flash("Please enter your name.")
            return redirect(url_for("book", movie_id=movie_id))
        if not email or "@" not in email:
            flash("Please enter a valid email.")
            return redirect(url_for("book", movie_id=movie_id))
        try:
            seats = int(seats_str)
            if seats < 1 or seats > 10:
                flash("Seats must be between 1 and 10.")
                return redirect(url_for("book", movie_id=movie_id))
        except ValueError:
            flash("Invalid number of seats.")
            return redirect(url_for("book", movie_id=movie_id))

        if seats > movie.available_seats:
            flash(f"Only {movie.available_seats} seats left!")
            return redirect(url_for("book", movie_id=movie_id))
        movie.available_seats -= seats
        booking = Booking(
            movie_id=movie.id,
            name=name,
            email=email,
            seats=seats,
            total_price=seats * movie.price,
        )
        db.session.add(booking)
        db.session.commit()
        return redirect(url_for("success", booking_id=booking.id))
    return render_template("book.html", movie=movie)
@app.route("/success/<int:booking_id>")
def success(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    return render_template("success.html", booking=booking, movie=booking.movie)
@app.route("/bookings")
def all_bookings():
    bookings = Booking.query.all()
    return render_template("bookings.html", bookings=bookings)
@app.route("/cancel/<int:booking_id>")
def cancel(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    movie = booking.movie
    movie.available_seats += booking.seats
    db.session.delete(booking)
    db.session.commit()
    flash("Booking cancelled successfully!")
    return redirect(url_for("all_bookings"))
if __name__ == "__main__":
    with app.app_context():
        db.create_all() 
    app.run(debug=True)
