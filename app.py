"""
Flask-Based Attendance Email Notification System
Main application file handling routes and business logic
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# Import configuration and database modules
import  config
from db import validate_user, save_attendance, get_db_connection

# Initialize Flask application
app = Flask(__name__)
app.secret_key = config.SECRET_KEY


@app.route('/')
def index():
    """
    Default route - redirects to login page
    """
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    Login route - handles user authentication
    GET: Display login form
    POST: Validate credentials and create session
    """
    if request.method == 'POST':
        # Get form data
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Validate against hardcoded credentials OR database
        if (username == config.ADMIN_USERNAME and password == config.ADMIN_PASSWORD) or \
           validate_user(username, password):
            # Create session for authenticated user
            session['logged_in'] = True
            session['username'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('attendance'))
        else:
            # Show error for invalid credentials
            flash('Invalid username or password!', 'error')
            return render_template('login.html')
    
    # GET request - display login form
    return render_template('login.html')


@app.route('/attendance', methods=['GET', 'POST'])
def attendance():
    """
    Attendance route - handles attendance form submission
    Requires user to be logged in
    GET: Display attendance form
    POST: Process attendance and send email
    """
    # Check if user is logged in
    if not session.get('logged_in'):
        flash('Please login first!', 'error')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        # Get form data
        class_name = request.form.get('class_name')
        rolls = request.form.get('rolls')
        email = request.form.get('email')
        
        # Validate form inputs
        if not class_name or not rolls or not email:
            flash('All fields are required!', 'error')
            return render_template('attendance.html')
        
        # Try to send email
        email_sent = send_email(class_name, rolls, email)
        
        if email_sent:
            # Save attendance to database
            db_saved = save_attendance(class_name, rolls, email)
            
            if db_saved:
                flash('Attendance recorded and email sent successfully!', 'success')
                return render_template('success.html', 
                                       class_name=class_name, 
                                       rolls=rolls, 
                                       email=email)
            else:
                flash('Email sent but failed to save to database!', 'warning')
                return render_template('attendance.html')
        else:
            flash('Failed to send email! Check SMTP configuration.', 'error')
            return render_template('attendance.html')
    
    # GET request - display attendance form
    return render_template('attendance.html')


@app.route('/logout')
def logout():
    """
    Logout route - destroys user session
    """
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))


def send_email(class_name, rolls, recipient_email):
    """
    Sends attendance notification email using Gmail SMTP
    Returns True if email sent successfully, False otherwise
    """
    try:
        # Create email message
        message = MIMEMultipart()
        message['From'] = config.SENDER_EMAIL
        message['To'] = recipient_email
        message['Subject'] = f'Attendance Notification - {class_name}'
        
        # Email body content
        body = f"""
        Attendance Notification
        
        Class/Section: {class_name}
        Roll Numbers: {rolls}
        Date & Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        
        This is an automated attendance notification email.
        
        Regards,
        Attendance Management System
        """
        
        message.attach(MIMEText(body, 'plain'))
        
        # Connect to Gmail SMTP server
        server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
        server.starttls()  # Enable TLS encryption
        
        # Login to email account
        server.login(config.SENDER_EMAIL, config.SENDER_PASSWORD)
        
        # Send email
        server.send_message(message)
        server.quit()
        
        return True
    except Exception as e:
        print(f"Email sending error: {e}")
        return False


# Test database connection on startup
@app.before_request
def check_db_connection():
    """
    Checks database connection before first request
    Warns if database is not accessible
    """
    if not hasattr(app, 'db_checked'):
        connection = get_db_connection()
        if connection:
            print("✓ Database connection successful")
            connection.close()
        else:
            print("✗ Database connection failed - Check config.py settings")
        app.db_checked = True


if __name__ == '__main__':
    # Run Flask development server
    app.run(debug=True, host='0.0.0.0', port=5000)
