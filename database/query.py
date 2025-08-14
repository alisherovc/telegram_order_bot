from .config import get_connection

conn = get_connection()

conn = get_connection()
conn.autocommit = True
def is_registered_user(chat_id):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE chat_id = ?", (chat_id, ))
        user = cursor.fetchone()
        return user 
    except Exception as error:
        print("User tekshirishda xatolik: ", error)
    finally:
        cursor.close()
        conn.commit()


def register_user(chat_id, full_name, phone_number):
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users(chat_id, full_name, phone_number) VALUES(?,?,?)", (chat_id, full_name, phone_number))
    except Exception as error:
        print("User saqlashda xatolik mavjud: ", error)
    finally:
        cursor.close()
        conn.commit()

def get_all_foods():
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM foods")
        foods = cursor.fetchall()
        return foods
            
    except Exception as error:
        print("Foods olishda xatolik yuzaga keldi: ", error)
    finally:
        cursor.close()
        conn.commit()


def get_food_with_id(food_id):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM foods WHERE id=?", (food_id, ))
        food = cursor.fetchone()
        return food            
    except Exception as error:
        print("Food olishda xatolik yuzaga keldi: ", error)
    finally:
        cursor.close()
        conn.commit()

def save_order(food_id, user_id, quantity, lat, long):
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO orders(user_id, food_id, quantity, latitude, longitude) VALUES(?,?,?,?,?)", (user_id, food_id, quantity, lat, long))
        food = cursor.fetchone()
        return food 
            
    except Exception as error:
        print("Order yaratishda xatolik yuzaga keldi: ", error)
    finally:
        cursor.close()
        conn.commit()


def is_admin_user(chat_id):
    try: 
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE chat_id=?", (chat_id, ))
        user = cursor.fetchone()
        return user is not None and user[4]==1
    except Exception as e:
        print("Adminlikka tekshirishda hatolik bor: ", e)


def create_food(name, image_path, price, desc):
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO foods(name, image_path, price, description) VALUES(?, ?, ?, ?)", (name, image_path, price, desc))
            
    except Exception as error:
        print("Food yaratishda xatolik yuzaga keldi: ", error)
    finally:
        cursor.close()
        conn.commit()


def delete_food(food_id):
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM foods WHERE id=?", (food_id, ))
    except Exception as e:
        print("Food delete qilishda xatolik bor: ", e) 
