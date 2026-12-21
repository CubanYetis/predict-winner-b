"""Tiny demo app: look up users by name."""


def get_user(db, name):
    return db.execute("SELECT * FROM users WHERE name = ?", (name,)).fetchone()
