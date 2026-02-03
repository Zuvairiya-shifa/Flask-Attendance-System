"""
Database connection and operations module
Uses pymysql to interact with MySQL database
"""

import pymysql
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME


def get_db_connection():
    """
    Establishes and returns a connection to the MySQL database
    Returns None if connection fails
    """
    try:
        connection = pymysql.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            cursorclass=pymysql.cursors.DictCursor
        )
        return connection
    except pymysql.Error as e:
        print(f"Database connection error: {e}")
        return None


def validate_user(username, password):
    """
    Validates user credentials against the database
    Returns True if user exists with matching password, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False
    
    try:
        with connection.cursor() as cursor:
            # Query to check if username and password match
            sql = "SELECT * FROM users WHERE username = %s AND password = %s"
            cursor.execute(sql, (username, password))
            result = cursor.fetchone()
            
            # Return True if user found, False otherwise
            return result is not None
    except pymysql.Error as e:
        print(f"Database query error: {e}")
        return False
    finally:
        connection.close()


def save_attendance(class_name, rolls, email):
    """
    Saves attendance record to the database
    Returns True if successful, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False
    
    try:
        with connection.cursor() as cursor:
            # Insert attendance record with current timestamp
            sql = """
            INSERT INTO attendance (class_name, rolls, email, timestamp) 
            VALUES (%s, %s, %s, NOW())
            """
            cursor.execute(sql, (class_name, rolls, email))
            connection.commit()
            return True
    except pymysql.Error as e:
        print(f"Database insert error: {e}")
        return False
    finally:
        connection.close()
