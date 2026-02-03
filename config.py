"""
Configuration file for Flask Attendance Email System
Contains all sensitive credentials and configuration settings
"""

# Flask Configuration
SECRET_KEY = 'your-secret-key-change-this-in-production'

# MySQL Database Configuration
DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = 'Zuva@2007'  # Change this to your MySQL password
DB_NAME = 'attendance_db'

# SMTP Email Configuration (Gmail)
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587
SENDER_EMAIL = 'sulthanshifa0@gmail.com'  # Change to your Gmail
SENDER_PASSWORD = 'njxt qtdv cxhc gocj'  # Use Gmail App Password, NOT regular password

# Hardcoded Login Credentials (for demo purposes)
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'admin123'
