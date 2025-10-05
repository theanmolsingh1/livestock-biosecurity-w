#!/usr/bin/env python3
"""
Run script for LivestockGuard Flask Application
"""

import os
import sys
from app import app, init_db

def main():
    """Main function to run the Flask application"""
    print("🛡️ LivestockGuard Flask Application")
    print("=" * 50)
    
    # Initialize database
    print("Initializing database...")
    init_db()
    print("✅ Database initialized")
    
    # Check if sample data should be loaded
    if len(sys.argv) > 1 and sys.argv[1] == '--sample-data':
        print("\n📊 Loading sample data...")
        try:
            from init_sample_data import init_sample_data
            init_sample_data()
        except Exception as e:
            print(f"❌ Error loading sample data: {e}")
    
    print("\n🚀 Starting Flask production server...")
    print("📍 Open your browser and go to: http://localhost:5000")
    print("💡 Use Ctrl+C to stop the server")
    print("=" * 50)
    
    # Run the Flask app in production mode
    app.run(
        debug=False,
        host='127.0.0.1',
        port=5000,
        use_reloader=False
    )

if __name__ == '__main__':
    main()