"""
Database Setup Script
Run this script to create the database and tables automatically
No need for MySQL command line tools!
"""

import pymysql
import sys

# Database configuration
DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = input("Enter MySQL root password: ")

print("\n🔄 Connecting to MySQL server...")

try:
    # Connect to MySQL server (without selecting database)
    connection = pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        cursorclass=pymysql.cursors.DictCursor
    )
    
    print("✅ Connected to MySQL server successfully!")
    
    with connection.cursor() as cursor:
        # Create database
        print("\n🔄 Creating database 'attendance_db'...")
        cursor.execute("CREATE DATABASE IF NOT EXISTS attendance_db")
        print("✅ Database created!")
        
        # Use the database
        cursor.execute("USE attendance_db")
        
        # Create users table
        print("\n🔄 Creating 'users' table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT PRIMARY KEY AUTO_INCREMENT,
                username VARCHAR(50) NOT NULL UNIQUE,
                password VARCHAR(100) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        print("✅ Users table created!")
        
        # Create attendance table
        print("\n🔄 Creating 'attendance' table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INT PRIMARY KEY AUTO_INCREMENT,
                class_name VARCHAR(100) NOT NULL,
                rolls TEXT NOT NULL,
                email VARCHAR(100) NOT NULL,
                timestamp DATETIME NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        print("✅ Attendance table created!")
        
        # Insert sample users
        print("\n🔄 Inserting sample users...")
        try:
            cursor.execute("INSERT INTO users (username, password) VALUES ('admin', 'admin123')")
            cursor.execute("INSERT INTO users (username, password) VALUES ('teacher1', 'pass123')")
            print("✅ Sample users inserted!")
        except pymysql.err.IntegrityError:
            print("ℹ️  Sample users already exist, skipping...")
        
        connection.commit()
        
        # Show created tables
        print("\n📋 Tables in database:")
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        for table in tables:
            print(f"  - {list(table.values())[0]}")
        
        print("\n✅ Database setup completed successfully!")
        print("\n📝 Sample credentials:")
        print("   Username: admin")
        print("   Password: admin123")
        print("\n🚀 You can now run: python app.py")
        
except pymysql.err.OperationalError as e:
    print(f"\n❌ Error: Could not connect to MySQL server")
    print(f"   Make sure MySQL is running and password is correct")
    print(f"   Details: {e}")
    sys.exit(1)
except Exception as e:
    print(f"\n❌ Error: {e}")
    sys.exit(1)
finally:
    if 'connection' in locals():
        connection.close()
