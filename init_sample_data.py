#!/usr/bin/env python3
"""
Initialize sample data for the LivestockGuard Flask application
"""

import sqlite3
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta
import random

DATABASE = 'livestock_biosecurity.db'

def init_sample_data():
    """Initialize the database with sample data"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Create sample users
    sample_users = [
        {
            'name': 'John Farmer',
            'email': 'farmer@demo.com',
            'password': 'demo123',
            'role': 'FARMER'
        },
        {
            'name': 'Dr. Sarah Smith',
            'email': 'vet@demo.com', 
            'password': 'demo123',
            'role': 'VET'
        },
        {
            'name': 'Admin User',
            'email': 'admin@demo.com',
            'password': 'demo123',
            'role': 'ADMIN'
        },
        {
            'name': 'Mike Johnson',
            'email': 'officer@demo.com',
            'password': 'demo123', 
            'role': 'OFFICER'
        }
    ]
    
    print("Creating sample users...")
    user_ids = []
    for user in sample_users:
        password_hash = generate_password_hash(user['password'])
        cursor.execute('''
            INSERT INTO users (name, email, password_hash, role)
            VALUES (?, ?, ?, ?)
        ''', (user['name'], user['email'], password_hash, user['role']))
        user_ids.append(cursor.lastrowid)
        print(f"Created user: {user['name']} ({user['email']})")
    
    # Create sample farms
    sample_farms = [
        {
            'user_id': user_ids[0],  # John Farmer
            'name': 'Green Valley Farm',
            'location': 'California, USA',
            'farm_type': 'Cattle Ranch',
            'livestock_count': 150
        },
        {
            'user_id': user_ids[0],  # John Farmer
            'name': 'Sunny Meadows',
            'location': 'Texas, USA', 
            'farm_type': 'Dairy Farm',
            'livestock_count': 85
        },
        {
            'user_id': user_ids[0],  # John Farmer
            'name': 'Hillside Poultry',
            'location': 'Iowa, USA',
            'farm_type': 'Poultry Farm', 
            'livestock_count': 2500
        }
    ]
    
    print("\nCreating sample farms...")
    for farm in sample_farms:
        cursor.execute('''
            INSERT INTO farms (user_id, name, location, farm_type, livestock_count)
            VALUES (?, ?, ?, ?, ?)
        ''', (farm['user_id'], farm['name'], farm['location'], farm['farm_type'], farm['livestock_count']))
        print(f"Created farm: {farm['name']} - {farm['farm_type']}")
    
    # Create sample protocols
    sample_protocols = [
        {
            'title': 'Daily Health Inspection',
            'description': 'Comprehensive daily health check protocol for all livestock',
            'category': 'Health Monitoring',
            'priority': 'HIGH',
            'steps': '''1. Visual inspection of all animals
2. Check for signs of illness or distress
3. Record any abnormalities
4. Report concerns to veterinarian
5. Update health records'''
        },
        {
            'title': 'Visitor Entry Protocol',
            'description': 'Biosecurity procedures for farm visitors',
            'category': 'Access Control',
            'priority': 'HIGH',
            'steps': '''1. Register all visitors
2. Provide protective equipment
3. Sanitize hands and footwear
4. Escort visitors at all times
5. Log visit details'''
        },
        {
            'title': 'Feed Storage Safety',
            'description': 'Proper storage and handling of animal feed',
            'category': 'Feed Safety',
            'priority': 'MEDIUM',
            'steps': '''1. Check storage conditions
2. Inspect for contamination
3. Rotate stock (FIFO method)
4. Record temperatures
5. Clean storage areas'''
        },
        {
            'title': 'Quarantine Procedures',
            'description': 'Isolation protocol for new or sick animals',
            'category': 'Disease Control',
            'priority': 'CRITICAL',
            'steps': '''1. Separate animals immediately
2. Set up isolated housing
3. Implement strict hygiene
4. Monitor health status
5. Veterinary examination'''
        }
    ]
    
    print("\nCreating sample protocols...")
    for protocol in sample_protocols:
        cursor.execute('''
            INSERT INTO protocols (title, description, category, priority, steps)
            VALUES (?, ?, ?, ?, ?)
        ''', (protocol['title'], protocol['description'], protocol['category'], protocol['priority'], protocol['steps']))
        print(f"Created protocol: {protocol['title']}")
    
    # Create sample training modules
    sample_modules = [
        {
            'title': 'Introduction to Biosecurity',
            'description': 'Basic principles and importance of farm biosecurity',
            'content': 'This module covers the fundamental concepts of biosecurity...',
            'duration': 45,
            'category': 'Fundamentals'
        },
        {
            'title': 'Disease Recognition',
            'description': 'Identifying common livestock diseases and symptoms',
            'content': 'Learn to recognize early signs of disease in livestock...',
            'duration': 60,
            'category': 'Health Management'
        },
        {
            'title': 'Emergency Response',
            'description': 'Procedures for handling biosecurity emergencies',
            'content': 'Step-by-step guide for emergency response procedures...',
            'duration': 30,
            'category': 'Emergency'
        }
    ]
    
    print("\nCreating sample training modules...")
    for module in sample_modules:
        cursor.execute('''
            INSERT INTO training_modules (title, description, content, duration, category)
            VALUES (?, ?, ?, ?, ?)
        ''', (module['title'], module['description'], module['content'], module['duration'], module['category']))
        print(f"Created training module: {module['title']}")
    
    # Create sample alerts
    sample_alerts = [
        {
            'user_id': user_ids[0],  # John Farmer
            'title': 'Disease Outbreak Alert',
            'message': 'Avian flu detected in neighboring county. Increase biosecurity measures immediately.',
            'type': 'CRITICAL',
            'is_read': False
        },
        {
            'user_id': user_ids[0],  # John Farmer
            'title': 'Training Reminder',
            'message': 'Your monthly biosecurity training is due. Complete by end of week.',
            'type': 'INFO',
            'is_read': False
        },
        {
            'user_id': user_ids[0],  # John Farmer
            'title': 'Compliance Check',
            'message': 'Quarterly compliance inspection scheduled for next week.',
            'type': 'WARNING',
            'is_read': True
        },
        {
            'user_id': user_ids[0],  # John Farmer
            'title': 'System Update',
            'message': 'New features added to your dashboard. Check them out!',
            'type': 'INFO',
            'is_read': False
        },
        {
            'user_id': user_ids[0],  # John Farmer
            'title': 'Weather Warning',
            'message': 'Severe weather expected. Secure livestock and equipment.',
            'type': 'WARNING',
            'is_read': False
        }
    ]
    
    print("\nCreating sample alerts...")
    for alert in sample_alerts:
        cursor.execute('''
            INSERT INTO alerts (user_id, title, message, type, is_read)
            VALUES (?, ?, ?, ?, ?)
        ''', (alert['user_id'], alert['title'], alert['message'], alert['type'], alert['is_read']))
        print(f"Created alert: {alert['title']} ({alert['type']})")
    
    conn.commit()
    conn.close()
    
    print("\n✅ Sample data initialization complete!")
    print("\nDemo Login Credentials:")
    print("👨‍🌾 Farmer: farmer@demo.com / demo123")
    print("⚕️ Veterinarian: vet@demo.com / demo123") 
    print("👑 Admin: admin@demo.com / demo123")
    print("👮‍♂️ Officer: officer@demo.com / demo123")

if __name__ == '__main__':
    init_sample_data()