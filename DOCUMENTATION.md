# LivestockGuard - Flask Application Documentation

## Table of Contents
1. [Overview](#overview)
2. [Features](#features)
3. [Architecture](#architecture)
4. [Technology Stack](#technology-stack)
5. [Installation & Setup](#installation--setup)
6. [Project Structure](#project-structure)
7. [Database Schema](#database-schema)
8. [API Endpoints](#api-endpoints)
9. [Authentication](#authentication)
10. [User Roles](#user-roles)
11. [Frontend Design](#frontend-design)
12. [Deployment](#deployment)
13. [Testing](#testing)
14. [Contributing](#contributing)
15. [License](#license)

## Overview

**LivestockGuard** is a comprehensive biosecurity management platform for livestock operations, built using Python Flask, HTML/CSS, and SQLite. This application provides farmers, veterinarians, and agricultural professionals with powerful tools to monitor, manage, and secure their livestock operations.

The platform features a modern UI with glass morphism design, advanced animations, and responsive layouts that work on all device sizes. It includes farm management, biosecurity protocols, training modules, real-time alerts, and compliance tracking.

## Features

### Authentication & Authorization
- Secure user registration and login
- Role-based access control (Farmer, Veterinarian, Officer, Researcher, Admin)
- Session management with Flask sessions
- Password hashing with Werkzeug security

### Farm Management
- Multi-farm support for large operations
- Livestock tracking and inventory
- Farm profile management
- Location and facility information

### Real-time Alerts & Notifications
- Disease outbreak alerts
- Compliance reminders
- Weather warnings
- System notifications
- Customizable alert preferences

### Biosecurity Protocols
- Interactive protocol checklists
- Step-by-step compliance guides
- Priority-based protocol management
- Custom protocol creation

### Training Modules
- Interactive learning content
- Progress tracking
- Certification programs
- Knowledge assessments

### Analytics Dashboard
- Real-time statistics
- Performance metrics
- Compliance scoring
- Risk assessment data

## Architecture

The LivestockGuard application follows a Model-View-Controller (MVC) architecture pattern with Flask as the web framework:

```
Client Browser
     ↓
[HTML Templates] ←→ [Flask Routes/Controllers] ←→ [SQLite Database]
     ↓
[CSS Styling & JavaScript]
```

### System Components

1. **Frontend Layer**
   - HTML templates rendered by Jinja2 templating engine
   - CSS styling with glass morphism effects and animations
   - JavaScript for interactive features and API calls

2. **Backend Layer**
   - Flask application handling HTTP requests
   - Route handlers for all application endpoints
   - Session management for user authentication
   - Database operations for data persistence

3. **Database Layer**
   - SQLite database for data storage
   - Tables for users, farms, protocols, training modules, and alerts
   - Relationships between entities

4. **Security Layer**
   - Password hashing with Werkzeug
   - Session-based authentication
   - Role-based access control

### Data Flow

1. User makes HTTP request to Flask application
2. Flask routes process the request and extract parameters
3. Controllers interact with database through SQLite operations
4. Data is retrieved/modified in the SQLite database
5. Controllers format data for presentation
6. Jinja2 templates render HTML with data
7. Browser displays rendered HTML to user
8. JavaScript enhances user experience with interactivity

## Technology Stack

### Backend
- **Python 3.8+** - Core programming language
- **Flask 3.0** - Web framework
- **SQLite** - Database (easily upgradeable to PostgreSQL/MySQL)
- **Werkzeug** - Security utilities
- **PyJWT** - JSON Web Token handling (for future enhancements)

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Advanced styling with animations
- **Vanilla JavaScript** - Interactive functionality
- **Lucide Icons** - Beautiful icon library
- **Jinja2** - Templating engine

### Styling Features
- **Glass Morphism** - Modern translucent UI elements
- **Advanced Animations** - Smooth transitions and micro-interactions
- **Responsive Design** - Mobile-first approach
- **Dark Theme** - Professional color scheme
- **Gradient Effects** - Beautiful visual enhancements

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone/Download the Project
```bash
# If you have git
git clone <repository-url>
cd livestock-biosecurity-flask

# Or extract the zip file and navigate to the directory
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
# Run with sample data (recommended for first time)
python run.py --sample-data

# Or run without sample data
python run.py
```

### Step 4: Access the Application
Open your web browser and navigate to:
```
http://localhost:5000
```

## Project Structure

```
livestock-biosecurity-flask/
├── app.py                      # Main Flask application
├── run.py                      # Application runner script
├── init_sample_data.py         # Sample data initialization
├── requirements.txt            # Python dependencies
├── livestock_biosecurity.db    # SQLite database (created on first run)
├── static/                     # Static assets
│   ├── css/
│   │   └── main.css           # Main stylesheet with glass morphism
│   └── js/
│       └── main.js            # JavaScript functionality
└── templates/                  # Jinja2 templates
    ├── base.html              # Base template
    ├── index.html             # Landing page
    ├── auth/                  # Authentication templates
    │   ├── login.html
    │   └── register.html
    └── dashboard/             # Dashboard templates
        ├── base.html          # Dashboard base template
        ├── index.html         # Dashboard overview
        ├── farms.html         # Farm management
        ├── protocols.html     # Biosecurity protocols
        ├── training.html      # Training modules
        └── alerts.html        # Alerts & notifications
```

## Database Schema

The application uses SQLite with the following main tables:

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'FARMER',
    admin_name TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### Farms Table
```sql
CREATE TABLE farms (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    location TEXT NOT NULL,
    farm_type TEXT NOT NULL,
    livestock_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
)
```

### Protocols Table
```sql
CREATE TABLE protocols (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    category TEXT NOT NULL,
    priority TEXT NOT NULL DEFAULT 'MEDIUM',
    steps TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### Training Modules Table
```sql
CREATE TABLE training_modules (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    content TEXT,
    duration INTEGER DEFAULT 0,
    category TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### Alerts Table
```sql
CREATE TABLE alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    title TEXT NOT NULL,
    message TEXT NOT NULL,
    type TEXT NOT NULL DEFAULT 'INFO',
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
)
```

## API Endpoints

### Public Routes
- `GET /` - Landing page
- `GET /login` - Login page
- `POST /login` - Process login
- `GET /register` - Registration page
- `POST /register` - Process registration
- `GET /logout` - Logout user

### Protected Routes (Require Authentication)
- `GET /dashboard` - Dashboard overview
- `GET /dashboard/farms` - Farm management
- `POST /dashboard/farms/add` - Add new farm
- `GET /dashboard/farms/<int:farm_id>` - View farm details
- `GET /dashboard/farms/edit/<int:farm_id>` - Edit farm form
- `POST /dashboard/farms/edit/<int:farm_id>` - Update farm
- `POST /dashboard/farms/delete/<int:farm_id>` - Delete farm
- `GET /dashboard/protocols` - Biosecurity protocols
- `GET /dashboard/training` - Training modules
- `GET /dashboard/alerts` - Alerts and notifications
- `POST /api/mark_alert_read/<int:alert_id>` - Mark alert as read
- `GET /dashboard/admin/farmers` - Admin view of farmers
- `GET /dashboard/admin/compliance` - Admin compliance reports
- `GET /dashboard/admin/alerts` - Admin system alerts

## Authentication

The application uses Flask session-based authentication:

1. **Login Process**
   - User submits email and password
   - Application hashes password and compares with stored hash
   - If valid, creates session with user ID and role
   - Redirects to dashboard

2. **Session Management**
   - User ID and role stored in Flask session
   - Session used to identify user on subsequent requests
   - Session cleared on logout

3. **Protected Routes**
   - Decorator `@login_required` protects routes
   - Checks for user ID in session
   - Redirects to login if not authenticated

4. **Password Security**
   - Passwords hashed using Werkzeug's `generate_password_hash`
   - Verification using `check_password_hash`
   - Salted hashes for security

## User Roles

The application supports multiple user roles with different permissions:

### Farmer
- Default role for farm owners
- Manage their own farms
- View biosecurity protocols
- Access training modules
- Receive personalized alerts
- Track compliance

### Admin
- Government or organization administrators
- View all farmers under their jurisdiction
- Monitor compliance across farms
- Generate system-wide reports
- Manage system alerts

### Veterinarian (Future Enhancement)
- Access to health data across farms
- Issue health alerts
- Provide expert recommendations

### Officer (Future Enhancement)
- Regulatory compliance officers
- Conduct inspections
- Generate compliance reports

### Researcher (Future Enhancement)
- Access anonymized data for research
- Generate statistical reports
- Contribute to protocol development

## Frontend Design

### UI/UX Features

#### Glass Morphism UI
- Translucent elements with backdrop blur effects
- Modern aesthetic with depth and layering
- Smooth animations and transitions

#### Advanced Styling
- **Gradient Text Effects** - Beautiful animated gradients
- **Floating Elements** - Subtle background animations
- **Interactive Hover States** - Enhanced user feedback
- **Responsive Layout** - Works on all device sizes

#### Color Scheme
- **Primary**: Emerald Green (#10b981)
- **Secondary**: Cyan Blue (#06b6d4)
- **Accent**: Deep Purple (#8b5cf6)
- **Background**: Dark Slate (#0f172a to #1e293b)

### Custom Styling Classes
- `.glass` - Basic glass morphism effect
- `.glass-strong` - Enhanced glass morphism
- `.card` - Content cards with hover effects
- `.btn-primary` - Primary action buttons
- `.gradient-text` - Animated gradient text
- `.animate-float` - Floating animation
- `.animate-blob` - Blob morphing animation

### Responsive Design
- Mobile-first approach
- Flexible grid layouts
- Adaptive components for all screen sizes
- Touch-friendly interface elements

## Deployment

### For Production

1. **Use a Production WSGI Server**:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

2. **Environment Variables**:
```bash
export FLASK_ENV=production
export SECRET_KEY=your-secret-key-here
```

3. **Database Migration**:
For production, consider upgrading to PostgreSQL:
```python
# Update app.py to use PostgreSQL instead of SQLite
```

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

### Cloud Deployment Options
1. **Heroku** - Simple deployment with free tier
2. **AWS Elastic Beanstalk** - Scalable cloud deployment
3. **Google Cloud Run** - Containerized deployment
4. **Azure App Service** - Microsoft cloud platform

## Testing

### Manual Testing
1. Register new accounts with different roles
2. Test farm creation and management
3. Verify alert system functionality
4. Check responsive design on mobile devices
5. Test all navigation paths
6. Verify form validation and error handling

### Automated Testing
```bash
# Install testing dependencies
pip install pytest flask-testing

# Run tests (when implemented)
pytest tests/
```

### Testing Checklist
- [ ] User registration and login
- [ ] Role-based access control
- [ ] Farm CRUD operations
- [ ] Protocol viewing and tracking
- [ ] Training module access
- [ ] Alert system functionality
- [ ] Dashboard statistics
- [ ] Admin-specific features
- [ ] Responsive design on all devices
- [ ] Form validation and error handling
- [ ] Session management
- [ ] Database operations

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Development Guidelines
1. Follow PEP 8 coding standards
2. Write clear, descriptive commit messages
3. Include documentation for new features
4. Test all functionality before submitting
5. Keep pull requests focused on single features

### Feature Development Process
1. Identify user need or enhancement
2. Design implementation approach
3. Create database schema changes if needed
4. Implement backend logic
5. Create or modify frontend templates
6. Add JavaScript functionality if required
7. Test thoroughly
8. Document new features
9. Submit for review

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

### Common Issues

**Port Already in Use**:
```bash
# Kill process on port 5000
sudo lsof -t -i tcp:5000 | xargs kill -9
```

**Database Issues**:
```bash
# Delete database and reinitialize
rm livestock_biosecurity.db
python run.py --sample-data
```

**Style Issues**:
- Clear browser cache
- Check for CSS syntax errors
- Verify file paths

### Getting Help
- Check the console for error messages
- Review the Flask debug output
- Ensure all dependencies are installed

## Acknowledgments

- **Flask Community** - For the excellent web framework
- **Lucide Icons** - For the beautiful icon library
- **Modern CSS Techniques** - Glass morphism and animation inspiration

---

**Built with 💚 for farmers and agricultural professionals worldwide**

🚀 **Ready to secure your livestock operations? Start the application and explore the powerful features!**