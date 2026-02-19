import sqlite3
import os
from werkzeug.security import generate_password_hash

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(script_dir, "database.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

username = "admin"
password = "admin123"  # change to strong password
role = "Admin"

hashed_password = generate_password_hash(password)

cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
               (username, hashed_password, role))
conn.commit()
conn.close()

print("Admin user created!")