from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("bookings.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS bookings(
        booking_id TEXT PRIMARY KEY,
        customer_name TEXT,
        movie_name TEXT,
        seat_type TEXT,
        tickets INTEGER,
        comments TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/book", methods=["POST"])
def book():

    booking_id = request.form["booking_id"]
    customer_name = request.form["customer_name"]
    movie_name = request.form["movie_name"]
    seat_type = request.form["seat_type"]
    tickets = request.form["tickets"]
    comments = request.form["comments"]

    conn = sqlite3.connect("bookings.db")
    cur = conn.cursor()

    try:
        cur.execute("""
        INSERT INTO bookings VALUES(?,?,?,?,?,?)
        """, (
            booking_id,
            customer_name,
            movie_name,
            seat_type,
            tickets,
            comments
        ))

        conn.commit()

    except:
        pass

    conn.close()

    return redirect("/")


@app.route("/cancel/<booking_id>")
def cancel(booking_id):

    conn = sqlite3.connect("bookings.db")
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM bookings WHERE booking_id=?",
        (booking_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/view")


@app.route("/view")
def view():

    conn = sqlite3.connect("bookings.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM bookings")
    bookings = cur.fetchall()

    conn.close()

    return render_template(
        "bookings.html",
        bookings=bookings
    )


if __name__ == "__main__":
    app.run(debug=True)