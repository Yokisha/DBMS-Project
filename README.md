# Library Management

A small desktop program for a library, made for my sixth-semester database course. You can add, view and delete books, keep count of copies, and assign a book to a member.

It uses Python with Tkinter for the window and SQL Server for the data.

## Run it

1. In SQL Server, make a database called `Library1` with two tables: `Books` (BookID, Title, Author, Copies, MemberID) and `Members` (MemberID, Name). BookID should fill itself in.
2. Change the server name in `connect_db()` in `main.py` to your own.
3. Run:

```bash
pip install pyodbc
python main.py
```
