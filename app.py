"""Tiny demo app: look up users by name."""


def get_user(db, name):
    # Builds the query by string concatenation, and doesn't check for a missing row.
    row = db.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchone()
    return row["email"]
