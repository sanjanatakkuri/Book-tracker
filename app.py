from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, add_book, get_all_books, get_book, update_book, delete_book

app = Flask(__name__)
app.secret_key = "supersecretkey"
init_db()

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/dashboard")
def dashboard():
    books = get_all_books()
    total = len(books)
    read = len([b for b in books if b[3]=="Read"])
    unread = total - read
    return render_template("dashboard.html", total=total, read=read, unread=unread)

@app.route("/books")
def books():
    books = get_all_books()
    return render_template("books.html", books=books)

@app.route("/books/add", methods=["GET", "POST"])
def add_book_page():
    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]
        status = request.form.get("status", "Unread")
        print("DEBUG: Adding book ->", title, author, status)  # 👈 check console
        add_book(title, author, status)
        flash("Book added successfully!", "success")
        return redirect(url_for("books"))
    return render_template("add_book.html")


@app.route("/books/update/<int:book_id>", methods=["GET", "POST"])
def update_book_page(book_id):
    book = get_book(book_id)
    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]
        status = request.form["status"]
        update_book(book_id, title, author, status)
        flash("Book updated successfully!", "success")
        return redirect(url_for("books"))
    return render_template("update_book.html", book=book)

@app.route("/books/delete/<int:book_id>")
def delete_book_page(book_id):
    delete_book(book_id)
    flash("Book deleted!", "info")
    return redirect(url_for("books"))

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/settings")
def settings():
    return render_template("settings.html")

app.run(debug=True, port = 5003)
