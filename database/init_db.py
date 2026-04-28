from database.db_manager import init_db

if __name__ == "__main__":
    engine, _ = init_db()
    print("Database initialized successfully")
