# LivestockGuard - Flask Application

## Overview

**LivestockGuard** is a comprehensive biosecurity management platform for livestock operations, completely rebuilt using **Python Flask**, **HTML/CSS**, and **SQLite**. This application provides farmers, veterinarians, and agricultural professionals with powerful tools to monitor, manage, and secure their livestock operations.

##  Features

###  **Authentication & Authorization**
- Secure user registration and login
- Role-based access control (Farmer, Veterinarian, Officer, Researcher, Admin)
- Session management with Flask sessions
- Password hashing with Werkzeug security

###  **Farm Management**
- Multi-farm support for large operations
- Livestock tracking and inventory
- Farm profile management
- Location and facility information

### **Real-time Alerts & Notifications**
- Disease outbreak alerts
- Compliance reminders
- Weather warnings
- System notifications
- Customizable alert preferences

### **Biosecurity Protocols**
- Interactive protocol checklists
- Step-by-step compliance guides
- Priority-based protocol management
- Custom protocol creation

### 🎓 **Training Modules**
- Interactive learning content
- Progress tracking
- Certification programs
- Knowledge assessments

### 📊 **Analytics Dashboard**
- Real-time statistics
- Performance metrics
- Compliance scoring
- Risk assessment data

## 🛠️ Technology Stack

### Backend
- **Python 3.8+** - Core programming language
- **Flask 3.0** - Web framework
- **SQLite** - Database (easily upgradeable to PostgreSQL/MySQL)
- **Werkzeug** - Security utilities
- **PyJWT** - JSON Web Token handling

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Advanced styling with animations
- **Vanilla JavaScript** - Interactive functionality
- **Lucide Icons** - Beautiful icon library

### Styling Features
- **Glass Morphism** - Modern translucent UI elements
- **Advanced Animations** - Smooth transitions and micro-interactions
- **Responsive Design** - Mobile-first approach
- **Dark Theme** - Professional color scheme
- **Gradient Effects** - Beautiful visual enhancements

## 🚀 Installation & Setup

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

## 👥 Demo Accounts

The application comes with pre-configured demo accounts:

| Role | Email | Password | Description |
|------|-------|----------|-------------|
| 👨‍🌾 Farmer | `farmer@demo.com` | `demo123` | Farm owner with 3 sample farms |
| ⚕️ Veterinarian | `vet@demo.com` | `demo123` | Animal health professional |
| 👑 Admin | `admin@demo.com` | `demo123` | System administrator |
| 👮‍♂️ Officer | `officer@demo.com` | `demo123` | Compliance officer |

## 📁 Project Structure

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

## 🎨 Design Features

### Glass Morphism UI
- Translucent elements with backdrop blur effects
- Modern aesthetic with depth and layering
- Smooth animations and transitions

### Advanced Styling
- **Gradient Text Effects** - Beautiful animated gradients
- **Floating Elements** - Subtle background animations
- **Interactive Hover States** - Enhanced user feedback
- **Responsive Layout** - Works on all device sizes

### Color Scheme
- **Primary**: Emerald Green (#10b981)
- **Secondary**: Cyan Blue (#06b6d4)
- **Accent**: Deep Purple (#8b5cf6)
- **Background**: Dark Slate (#0f172a to #1e293b)

## 🔧 Development

### Adding New Features
1. **Backend**: Add routes in `app.py`
2. **Frontend**: Create templates in `templates/`
3. **Styling**: Update `static/css/main.css`
4. **JavaScript**: Add functionality to `static/js/main.js`

### Database Schema
The application uses SQLite with the following main tables:
- `users` - User accounts and authentication
- `farms` - Farm information and profiles
- `protocols` - Biosecurity protocols and checklists
- `training_modules` - Training content and progress
- `alerts` - Notifications and alerts

### Custom Styling Classes
- `.glass` - Basic glass morphism effect
- `.glass-strong` - Enhanced glass morphism
- `.card` - Content cards with hover effects
- `.btn-primary` - Primary action buttons
- `.gradient-text` - Animated gradient text
- `.animate-float` - Floating animation
- `.animate-blob` - Blob morphing animation

## 🚀 Deployment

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

## 🧪 Testing

### Manual Testing
1. Register new accounts with different roles
2. Test farm creation and management
3. Verify alert system functionality
4. Check responsive design on mobile devices

### Automated Testing
```bash
# Install testing dependencies
pip install pytest flask-testing

# Run tests (when implemented)
pytest tests/
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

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

## 🌟 Acknowledgments

- **Flask Community** - For the excellent web framework
- **Lucide Icons** - For the beautiful icon library
- **Modern CSS Techniques** - Glass morphism and animation inspiration

---

**Built with 💚 for farmers and agricultural professionals worldwide**

🚀 **Ready to secure your livestock operations? Start the application and explore the powerful features!**