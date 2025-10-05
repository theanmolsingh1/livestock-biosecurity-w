from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import sqlite3
import os
from datetime import datetime, timedelta
import jwt
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
app.config['JWT_SECRET_KEY'] = secrets.token_hex(32)

# Database setup
DATABASE = 'livestock_biosecurity.db'

# Connection pooling for better performance
def get_db_connection():
    conn = sqlite3.connect(DATABASE, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    # Optimize SQLite performance
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute("PRAGMA cache_size=10000")
    conn.execute("PRAGMA temp_store=memory")
    return conn

def init_db():
    """Initialize the database with required tables"""
    conn = get_db_connection()
    
    # Users table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'FARMER',
            admin_name TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Farms table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS farms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            location TEXT NOT NULL,
            farm_type TEXT NOT NULL,
            livestock_count INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Protocols table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS protocols (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            category TEXT NOT NULL,
            priority TEXT NOT NULL DEFAULT 'MEDIUM',
            steps TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Training modules table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS training_modules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            content TEXT,
            duration INTEGER DEFAULT 0,
            category TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Alerts table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            title TEXT NOT NULL,
            message TEXT NOT NULL,
            type TEXT NOT NULL DEFAULT 'INFO',
            is_read BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    conn.commit()
    conn.close()

def login_required(f):
    """Decorator to require login for protected routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def get_current_user():
    """Get current user from session"""
    if 'user_id' in session:
        conn = get_db_connection()
        user = conn.execute(
            'SELECT * FROM users WHERE id = ?', (session['user_id'],)
        ).fetchone()
        conn.close()
        return user
    return None

# Routes
@app.route('/')
def index():
    """Landing page"""
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        role = request.form.get('role')
        
        # Only allow farmer role
        if role and role.lower() != 'farmer':
            flash('Only farmer accounts are allowed', 'error')
            return render_template('auth/login.html')
        
        conn = get_db_connection()
        user = conn.execute(
            'SELECT * FROM users WHERE email = ?', (email,)
        ).fetchone()
        conn.close()
        
        if user and check_password_hash(user['password_hash'], password):
            # Check if the role matches
            if user['role'].lower() != 'farmer':
                flash('Only farmer accounts are allowed', 'error')
                return render_template('auth/login.html')
            
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['user_role'] = user['role']
            
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('auth/login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registration page"""
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        role = 'FARMER'  # Only allow farmer role
        
        conn = get_db_connection()
        
        # Check if user already exists
        existing_user = conn.execute(
            'SELECT id FROM users WHERE email = ?', (email,)
        ).fetchone()
        
        if existing_user:
            flash('Email already registered', 'error')
            conn.close()
            return render_template('auth/register.html')
        
        # Create new user
        password_hash = generate_password_hash(password)
        conn.execute(
            'INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)',
            (name, email, password_hash, role)
        )
        conn.commit()
        conn.close()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('auth/register.html')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    flash('You have been logged out', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard overview"""
    user = get_current_user()
    
    conn = get_db_connection()
    
    # Get user's farms count
    farms_count = conn.execute(
        'SELECT COUNT(*) as count FROM farms WHERE user_id = ?', (user['id'],)
    ).fetchone()['count']
    
    # Get unread alerts count
    alerts_count = conn.execute(
        'SELECT COUNT(*) as count FROM alerts WHERE user_id = ? AND is_read = FALSE', (user['id'],)
    ).fetchone()['count']
    
    # Get recent alerts
    recent_alerts = conn.execute(
        'SELECT * FROM alerts WHERE user_id = ? ORDER BY created_at DESC LIMIT 5', (user['id'],)
    ).fetchall()
    
    conn.close()
    
    return render_template('dashboard/index.html', 
                         user=user, 
                         farms_count=farms_count,
                         alerts_count=alerts_count,
                         recent_alerts=recent_alerts)

@app.route('/dashboard/farms')
@login_required
def farms():
    """Farms management"""
    user = get_current_user()
    
    conn = get_db_connection()
    user_farms = conn.execute(
        'SELECT * FROM farms WHERE user_id = ? ORDER BY created_at DESC', (user['id'],)
    ).fetchall()
    conn.close()
    
    return render_template('dashboard/farms.html', user=user, farms=user_farms)

@app.route('/dashboard/protocols')
@login_required
def protocols():
    """Biosecurity protocols"""
    user = get_current_user()
    
    conn = get_db_connection()
    all_protocols = conn.execute(
        'SELECT * FROM protocols ORDER BY priority DESC, created_at DESC'
    ).fetchall()
    conn.close()
    
    # Default values for completion statistics (will be calculated client-side)
    completion_data = {
        'completion_percentage': 0,
        'completed_protocols': 0,
        'in_progress_protocols': 0,
        'pending_protocols': len(all_protocols)
    }
    
    return render_template('dashboard/protocols.html', user=user, protocols=all_protocols, **completion_data)

@app.route('/dashboard/training')
@login_required
def training():
    """Training modules"""
    user = get_current_user()
    
    conn = get_db_connection()
    modules = conn.execute(
        'SELECT * FROM training_modules ORDER BY created_at DESC'
    ).fetchall()
    conn.close()
    
    return render_template('dashboard/training.html', user=user, modules=modules)

@app.route('/dashboard/alerts')
@login_required
def alerts():
    """Alerts and notifications"""
    user = get_current_user()
    
    conn = get_db_connection()
    user_alerts = conn.execute(
        'SELECT * FROM alerts WHERE user_id = ? ORDER BY created_at DESC', (user['id'],)
    ).fetchall()
    conn.close()
    
    return render_template('dashboard/alerts.html', user=user, alerts=user_alerts)

@app.route('/api/mark_alert_read/<int:alert_id>', methods=['POST'])
@login_required
def mark_alert_read(alert_id):
    """Mark alert as read"""
    conn = get_db_connection()
    conn.execute(
        'UPDATE alerts SET is_read = TRUE WHERE id = ? AND user_id = ?', 
        (alert_id, session['user_id'])
    )
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/dashboard/farms/add', methods=['POST'])
@login_required
def add_farm():
    """Add a new farm"""
    try:
        name = request.form['name']
        location = request.form['location']
        farm_type = request.form['farm_type']
        livestock_count = request.form.get('livestock_count', 0)
        
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO farms (user_id, name, location, farm_type, livestock_count) VALUES (?, ?, ?, ?, ?)',
            (session['user_id'], name, location, farm_type, livestock_count)
        )
        conn.commit()
        conn.close()
        
        flash('Farm added successfully!', 'success')
        return redirect(url_for('farms'))
    except Exception as e:
        flash('Error adding farm. Please try again.', 'error')
        return redirect(url_for('farms'))

@app.route('/dashboard/farms/delete/<int:farm_id>', methods=['POST'])
@login_required
def delete_farm(farm_id):
    """Delete a farm"""
    try:
        conn = get_db_connection()
        # Verify farm belongs to current user
        farm = conn.execute(
            'SELECT id FROM farms WHERE id = ? AND user_id = ?', 
            (farm_id, session['user_id'])
        ).fetchone()
        
        if farm:
            conn.execute('DELETE FROM farms WHERE id = ? AND user_id = ?', (farm_id, session['user_id']))
            conn.commit()
            conn.close()
            return jsonify({'success': True, 'message': 'Farm deleted successfully'})
        else:
            conn.close()
            return jsonify({'success': False, 'message': 'Farm not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': 'Error deleting farm'}), 500

@app.route('/dashboard/farms/<int:farm_id>')
@login_required
def farm_details(farm_id):
    """View farm details"""
    user = get_current_user()
    
    conn = get_db_connection()
    farm = conn.execute(
        'SELECT * FROM farms WHERE id = ? AND user_id = ?', 
        (farm_id, session['user_id'])
    ).fetchone()
    conn.close()
    
    if not farm:
        flash('Farm not found', 'error')
        return redirect(url_for('farms'))
    
    return render_template('dashboard/farm_details.html', user=user, farm=farm)

@app.route('/dashboard/farms/edit/<int:farm_id>', methods=['GET', 'POST'])
@login_required
def edit_farm(farm_id):
    """Edit farm details"""
    user = get_current_user()
    
    conn = get_db_connection()
    farm = conn.execute(
        'SELECT * FROM farms WHERE id = ? AND user_id = ?', 
        (farm_id, session['user_id'])
    ).fetchone()
    
    if not farm:
        conn.close()
        flash('Farm not found', 'error')
        return redirect(url_for('farms'))
    
    if request.method == 'POST':
        try:
            name = request.form['name']
            location = request.form['location']
            farm_type = request.form['farm_type']
            livestock_count = request.form.get('livestock_count', 0)
            
            conn.execute(
                'UPDATE farms SET name = ?, location = ?, farm_type = ?, livestock_count = ? WHERE id = ? AND user_id = ?',
                (name, location, farm_type, livestock_count, farm_id, session['user_id'])
            )
            conn.commit()
            conn.close()
            
            flash('Farm updated successfully!', 'success')
            return redirect(url_for('farms'))
        except Exception as e:
            flash('Error updating farm. Please try again.', 'error')
    
    conn.close()
    return render_template('dashboard/edit_farm.html', user=user, farm=farm)

@app.route('/dashboard/admin/farmers')
@login_required
def admin_farmers():
    """Admin view of all farmers"""
    user = get_current_user()
    
    # Check if user is admin
    if user['role'] != 'ADMIN':
        flash('Access denied. Admins only.', 'error')
        return redirect(url_for('dashboard'))
    
    conn = get_db_connection()
    
    # Get all farmers under this admin
    farmers = conn.execute('''
        SELECT u.*, COUNT(f.id) as farm_count 
        FROM users u 
        LEFT JOIN farms f ON u.id = f.user_id 
        WHERE u.role = 'FARMER' AND u.admin_name = ?
        GROUP BY u.id 
        ORDER BY u.name
    ''', (user['name'],)).fetchall()
    
    conn.close()
    
    return render_template('dashboard/admin_farmers.html', user=user, farmers=farmers)

@app.route('/dashboard/admin/compliance')
@login_required
def admin_compliance():
    """Admin compliance reports"""
    user = get_current_user()
    
    # Check if user is admin
    if user['role'] != 'ADMIN':
        flash('Access denied. Admins only.', 'error')
        return redirect(url_for('dashboard'))
    
    conn = get_db_connection()
    
    # Get compliance data for farmers under this admin
    compliance_data = conn.execute('''
        SELECT u.name, u.email, COUNT(f.id) as farm_count, 
               '98.5%' as compliance_score, 'Good' as status
        FROM users u 
        LEFT JOIN farms f ON u.id = f.user_id 
        WHERE u.role = 'FARMER' AND u.admin_name = ?
        GROUP BY u.id 
        ORDER BY u.name
    ''', (user['name'],)).fetchall()
    
    conn.close()
    
    return render_template('dashboard/admin_compliance.html', user=user, compliance_data=compliance_data)

@app.route('/dashboard/admin/alerts')
@login_required
def admin_alerts():
    """Admin system alerts"""
    user = get_current_user()
    
    # Check if user is admin
    if user['role'] != 'ADMIN':
        flash('Access denied. Admins only.', 'error')
        return redirect(url_for('dashboard'))
    
    conn = get_db_connection()
    
    # Get all system alerts for farmers under this admin
    all_alerts = conn.execute('''
        SELECT a.*, u.name as user_name, u.email as user_email
        FROM alerts a
        LEFT JOIN users u ON a.user_id = u.id
        WHERE u.admin_name = ?
        ORDER BY a.created_at DESC
    ''', (user['name'],)).fetchall()
    
    conn.close()
    
    return render_template('dashboard/admin_alerts.html', user=user, alerts=all_alerts)

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)