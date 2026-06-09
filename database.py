import mysql.connector
import os
from dotenv import load_dotenv

#*******************************# Database credentials from environment variables********************

load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME"),
    port=int(os.getenv("DB_PORT"))
)


cursor = conn.cursor()

# Create user table....

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS users(
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(255),
    email VARCHAR(255) UNIQUE,
    username VARCHAR(255) UNIQUE,
    password VARCHAR(255)
    )
    """
)
conn.commit()

#****************User ragistration******************
def register_user(full_name,email,username,password):
    try:
        cursor.execute(
            """
            INSERT INTO users
            (full_name,email,username,password)
            VALUES(%s,%s,%s,%s)
            """,
            (full_name,email,username,password)
        )

        conn.commit()
        return True

    except Exception as e:
        print("REGISTER ERROR:", e)
        return False
    
#***************************************user login*******************
def user_login(username,password):
    cursor.execute(
        """
        SELECT * FROM users
        WHERE username=%s 
        AND password=%s
        """,
        (username,password)
    )
    user = cursor.fetchone()
    return user
