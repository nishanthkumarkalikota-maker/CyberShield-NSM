import sqlite3

# Connect to database
conn = sqlite3.connect("cybershield.db")

# Create cursor
cursor = conn.cursor()

# Create alerts table
cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    timestamp TEXT,

    source_ip TEXT,

    attack_type TEXT,

    severity TEXT

)
""")

# Save changes
conn.commit()

# Close connection
conn.close()

print("Database and alerts table created successfully!")
