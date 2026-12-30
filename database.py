import sqlite3


DATABASE_NAME = "urbanrevive.db"


def create_database():
    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            asset_name TEXT NOT NULL,
            location TEXT NOT NULL,
            condition TEXT,
            underutilized_status TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_asset(asset_name, location, condition, status):
    create_database()

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO assets (
            asset_name,
            location,
            condition,
            underutilized_status
        )
        VALUES (?, ?, ?, ?)
    """, (asset_name, location, condition, status))

    connection.commit()
    connection.close()


def get_assets():
    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM assets")

    records = cursor.fetchall()

    connection.close()

    return records

def delete_asset(asset_id):
    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM assets WHERE id = ?",
        (asset_id,)
    )

    connection.commit()
    connection.close()

def update_asset(asset_id, asset_name, location, condition, status):
    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE assets
        SET asset_name = ?,
            location = ?,
            condition = ?,
            underutilized_status = ?
        WHERE id = ?
    """, (asset_name, location, condition, status, asset_id))

    connection.commit()

    print("Updated rows:",cursor.rowcount)
    
    connection.close()