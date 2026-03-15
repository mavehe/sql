from flask import Flask, redirect, url_for
import sqlite3

app = Flask(__name__)

def db():
    conn = sqlite3.connect("books.db")
    conn.row_factory = sqlite3.Row
    return conn

def init():
    conn = db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT
    )
    """)

    conn.execute("DELETE FROM books")

    conn.execute("INSERT INTO books VALUES (101,'Гаррі Поттер','Дж. К. Ролінг')")
    conn.execute("INSERT INTO books VALUES (102,'Гобіт','Дж. Р. Р. Толкін')")
    conn.execute("INSERT INTO books VALUES (103,'1984','Джордж Орвелл')")

    conn.commit()
    conn.close()

@app.route("/")
def index():
    conn = db()
    books = conn.execute("SELECT * FROM books").fetchall()
    conn.close()

    html = "<h1>Книги</h1>"

    for book in books:
        html += f"""
        <p>
        {book['id']} | {book['title']} | {book['author']}
        <a href="/delete/{book['id']}">Видалити</a>
        </p>
        """

    return html

@app.route("/delete/<int:id>")
def delete(id):
    conn = db()
    conn.execute("DELETE FROM books WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

if __name__ == "__main__":
    init()
    app.run(debug=True)