import tkinter as tk
from tkinter import ttk, messagebox
import pyodbc

# Database connection
def connect_db():
    return pyodbc.connect('DRIVER={SQL Server};SERVER=yokisha\SQLEXPRESS;DATABASE=Library1;Trusted_Connection=yes;')

# View Books with MemberID
def view_books():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT b.BookID, b.Title, b.Author, b.Copies, b.MemberID, m.Name AS MemberName
        FROM Books b
        LEFT JOIN Members m ON b.MemberID = m.MemberID
    """)
    rows = cursor.fetchall()
    conn.close()
    for row in book_tree.get_children():
        book_tree.delete(row)
    for row in rows:
        book_tree.insert("", tk.END, values=row)

# View Members
def view_members():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT MemberID, Name FROM Members")
    rows = cursor.fetchall()
    conn.close()
    for row in member_tree.get_children():
        member_tree.delete(row)
    for row in rows:
        member_tree.insert("", tk.END, values=row)

# Assign Book to Member
def assign_book():
    conn = connect_db()
    cursor = conn.cursor()
    member_id = entry_member_id.get()
    book_id = entry_book_id.get()

    cursor.execute("SELECT BookID FROM Books WHERE BookID = ?", (book_id,))
    book = cursor.fetchone()
    
    if book:
        cursor.execute("UPDATE Books SET MemberID = ? WHERE BookID = ?", (member_id, book[0]))
        messagebox.showinfo("Assigned", f"Book Assigned to Member ID {member_id}")
        conn.commit()
    else:
        messagebox.showerror("Error", "Book not found")
    
    conn.close()
    view_books()

# Add/Update Book
def add_book():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Books WHERE Title=?", (entry_title.get(),))
    existing_book = cursor.fetchone()
    
    if existing_book:
        cursor.execute("UPDATE Books SET Copies=Copies+? WHERE Title=?", (int(entry_copies.get()), entry_title.get()))
        messagebox.showinfo("Updated", "Copies Increased")
    else:
        cursor.execute("INSERT INTO Books (Title, Author, Copies) VALUES (?, ?, ?)",
                       (entry_title.get(), entry_author.get(), entry_copies.get()))
        messagebox.showinfo("Added", "Book Added")
    conn.commit()
    conn.close()
    view_books()

# Delete Book
def delete_book():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Books WHERE BookID=?", (entry_book_id.get(),))
    conn.commit()
    conn.close()
    messagebox.showinfo("Deleted", "Book Deleted")
    view_books()

# Tkinter UI Setup
root = tk.Tk()
root.title("Library Management System")

# Book Management UI
frame_books = tk.LabelFrame(root, text="Manage Books")
frame_books.pack(pady=10)

tk.Label(frame_books, text="Title").grid(row=0, column=0)
entry_title = tk.Entry(frame_books)
entry_title.grid(row=0, column=1)

tk.Label(frame_books, text="Author").grid(row=1, column=0)
entry_author = tk.Entry(frame_books)
entry_author.grid(row=1, column=1)

tk.Label(frame_books, text="Copies").grid(row=2, column=0)
entry_copies = tk.Entry(frame_books)
entry_copies.grid(row=2, column=1)

tk.Button(frame_books, text="Add/Update Book", command=add_book).grid(row=3, column=0, pady=5)
tk.Button(frame_books, text="Delete Book", command=delete_book).grid(row=3, column=1)
tk.Button(frame_books, text="View Books", command=view_books).grid(row=3, column=2)

# Assign Book to Member
tk.Label(frame_books, text="Book ID").grid(row=4, column=0)
entry_book_id = tk.Entry(frame_books)
entry_book_id.grid(row=4, column=1)

tk.Label(frame_books, text="Member ID").grid(row=5, column=0)
entry_member_id = tk.Entry(frame_books)
entry_member_id.grid(row=5, column=1)

tk.Button(frame_books, text="Assign Book", command=assign_book).grid(row=6, column=0, pady=5)

# Book Table
book_tree = ttk.Treeview(root, columns=("BookID", "Title", "Author", "Copies", "MemberID", "MemberName"), show="headings")
book_tree.heading("BookID", text="ID")
book_tree.heading("Title", text="Title")
book_tree.heading("Author", text="Author")
book_tree.heading("Copies", text="Copies")
book_tree.heading("MemberID", text="Member ID")
book_tree.heading("MemberName", text="Member Name")
book_tree.pack(pady=10)

# Member Management UI
frame_members = tk.LabelFrame(root, text="View Members")
frame_members.pack(pady=10)

tk.Button(frame_members, text="View Members", command=view_members).grid(row=0, column=0)

# Member Table
member_tree = ttk.Treeview(root, columns=("MemberID", "Name"), show="headings")
member_tree.heading("MemberID", text="ID")
member_tree.heading("Name", text="Name")
member_tree.pack(pady=10)

root.geometry("800x600")
root.mainloop()