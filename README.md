# Flask-Based Attendance Email Notification System

A complete Flask application for managing attendance and sending email notifications to recipients.

## 📋 Features

- ✅ User Authentication (Session-based login)
- ✅ Attendance Form Input
- ✅ Email Notifications via Gmail SMTP
- ✅ MySQL Database Integration
- ✅ Clean and Responsive UI
- ✅ Error Handling

## 🗂️ Project Structure

```
attendance_app/
│
├── app.py                  # Main Flask application
├── db.py                   # Database operations
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── database_setup.sql      # SQL commands for database setup
│
├── templates/
│   ├── login.html         # Login page
│   ├── attendance.html    # Attendance form page
│   └── success.html       # Success confirmation page
│
└── static/
    └── style.css          # CSS styling
```

## 🚀 Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up MySQL Database

Open MySQL Workbench or MySQL command line and run:

```bash
mysql -u root -p < database_setup.sql
```

Or manually execute the SQL commands from `database_setup.sql`

### 3. Configure Settings

Edit `config.py` and update the following:

```python
# MySQL Database
DB_PASSWORD = 'your_mysql_password'

# Gmail SMTP (use App Password, not regular password)
SENDER_EMAIL = 'your_email@gmail.com'
SENDER_PASSWORD = 'your_16_digit_app_password'
```

### 4. Generate Gmail App Password

1. Go to Google Account Settings
2. Enable 2-Step Verification
3. Go to Security → App Passwords
4. Generate a new app password for "Mail"
5. Copy the 16-digit password to `config.py`

### 5. Run the Application

```bash
python app.py
```

Visit: `http://localhost:5000`

## 🔐 Login Credentials

**Hardcoded Login:**
- Username: `admin`
- Password: `admin123`

**Database Login:**
- Any user added to the `users` table

## 📧 Email Configuration

Make sure to:
1. Use a Gmail account
2. Enable "Less secure app access" OR use App Password (recommended)
3. Update SMTP settings in `config.py`

## 🗄️ Database Tables

### users
- id (INT, PRIMARY KEY, AUTO_INCREMENT)
- username (VARCHAR)
- password (VARCHAR)
- created_at (TIMESTAMP)

### attendance
- id (INT, PRIMARY KEY, AUTO_INCREMENT)
- class_name (VARCHAR)
- rolls (TEXT)
- email (VARCHAR)
- timestamp (DATETIME)
- created_at (TIMESTAMP)

## 📝 Usage

1. Login with credentials
2. Enter class/section name
3. Enter roll numbers (comma-separated)
4. Enter recipient email address
5. Click "Send Attendance Email"
6. Email will be sent and data saved to database

## 🛠️ Technologies Used

- Flask 3.0.0
- PyMySQL 1.1.0
- HTML/CSS
- MySQL Database
- Gmail SMTP

## ⚠️ Important Notes

- Never commit `config.py` with real credentials to version control
- Use environment variables in production
- Always use App Passwords for Gmail (not regular password)
- Ensure MySQL server is running before starting the app

## 📄 License

This is a college mini-project for educational purposes.

## 👨‍💻 Author

Built as a Flask mini-project demonstration.
