import sqlite3

def get_connection():
    return sqlite3.connect("food_order.db")


def create_tables():
    conn = get_connection() 
    cursor = conn.cursor() 

    # users table create 
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
                   id INTEGER PRIMARY KEY AUTOINCREMENT, 
                   full_name VARCHAR(100), 
                   chat_id INTEGER, 
                   phone_number VARCHAR(13), 
                   is_admin BOOLEAN DEFAULT false 
                   )
                   """) 
    
    # foods table create
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS foods(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name VARCHAR(100),
                   image_path VARCHAR(200),
                   price INTEGER,
                   description TEXT
                   )
                   """) 
    
    # orders_table create
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   user_id INTEGER REFERENCES users(id),
                   food_id INTEGER REFERENCES users(id),
                   status VARCHAR(50) DEFAULT 'New',
                   longitude FLOAT,
                   latitude FLOAT, 
                   quantiity INTEGER
                   )
                   """) 


    cursor.close()
    conn.commit()
    conn.close() 


    