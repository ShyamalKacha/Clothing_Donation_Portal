# Clothing Donation Portal

A comprehensive web application for clothing donations with reward points system. Users can donate clothes, earn points, and redeem random discount coupons for various brands and categories.

## 🚀 Features

### User Features
- **User Registration & Authentication**: Secure signup and login system with password hashing
- **Donation Management**: Users can submit clothing donations with item details, category, and condition
- **Reward Points System**: Earn points based on donation condition (Good: 15, Fair: 10, Poor: 5)
- **Random Coupon Redemption**: Claim random discount coupons for specific brands/categories with variable discounts (5%-30%)
- **Donation History**: Track all past donations and earned points
- **Activity Notifications**: Receive real-time updates on donation status
- **Dashboard**: Personalized overview with statistics and quick actions
- **Responsive Design**: Works seamlessly on all device sizes

### Admin Features
- **Donation Review**: Admin panel to review and approve/reject user donations
- **Statistics Dashboard**: View system-wide donation statistics and analytics
- **Donation Management**: Complete control over all donations with status updates
- **User Activity Monitoring**: Track user activities and points

### Technical Features
- **Advanced Dark Theme**: Modern dark theme with enhanced text visibility
- **Animations & Transitions**: Smooth UI interactions and dynamic effects
- **Security**: Password hashing, secure sessions, and proper input validation
- **Database**: SQLite with SQLAlchemy ORM for efficient data management
- **Modern UI/UX**: Bootstrap 5 with custom CSS enhancements

## 🛠️ Technology Stack

- **Backend**: Python Flask (web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript, jQuery
- **Authentication**: Flask-Login
- **Templating**: Jinja2
- **Styling**: Custom CSS with enhanced dark theme
- **Icons**: Font Awesome
- **JavaScript**: Modern JavaScript for enhanced UX

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## 🚀 Installation

1. **Clone the repository**:
```bash
git clone <repository-url>
cd clothing-donation-portal
```

2. **Create a virtual environment**:
```bash
python -m venv venv
```

3. **Activate the virtual environment**:
   - On Windows:
```bash
venv\Scripts\activate
```
   - On macOS/Linux:
```bash
source venv/bin/activate
```

4. **Install dependencies**:
```bash
pip install -r requirements.txt
```

5. **Run the application**:
```bash
python app.py
```

6. **Access the application**:
Open your browser and navigate to `http://localhost:5000`

## 🏗️ Project Structure

```
clothing_donation_portal/
├── app.py                 # Main Flask application with all routes and models
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── static/
│   ├── css/
│   │   └── style.css     # Custom styling with enhanced dark theme
│   ├── js/
│   │   └── main.js       # Client-side JavaScript for enhanced UX
│   └── images/           # Project images
├── templates/
│   ├── base.html         # Base template with layout and navigation
│   ├── index.html        # Home page
│   ├── login.html        # User login form
│   ├── register.html     # User registration form
│   ├── dashboard.html    # User dashboard
│   ├── donate.html       # Donation submission form
│   ├── history.html      # Donation history
│   ├── claim_coupon.html # Random coupon redemption
│   ├── notifications.html # Activity notifications
│   └── admin/            # Admin panel templates
│       ├── admin_dashboard.html
│       ├── admin_login.html
│       └── donations.html
└── instance/
    └── donation_portal.db # SQLite database (created automatically)
```

## 📊 Database Models

### User
- `id`: Primary key (Integer)
- `username`: Unique username (String, 150 chars, not null)
- `email`: User email (String, 150 chars, not null) 
- `password`: Hashed password (String, 150 chars, not null)
- `points`: Accumulated reward points (Integer, default: 0)
- `date_created`: Registration timestamp (DateTime, default: now)
- `donations`: Relationship to donations
- `coupons`: Relationship to coupons
- `notifications`: Relationship to notifications

### Donation
- `id`: Primary key (Integer)
- `user_id`: Foreign key to User (Integer, not null)
- `item_name`: Description of donated item (String, 200 chars, not null)
- `category`: Item category (String, 100 chars, not null)
- `condition`: Item condition (String, 50 chars, not null)
- `points_earned`: Points awarded for donation (Integer, not null)
- `date_donated`: Donation timestamp (DateTime, default: now)
- `status`: Donation status (String, 50 chars, default: 'pending')

### Coupon
- `id`: Primary key (Integer)
- `user_id`: Foreign key to User (Integer, not null)
- `code`: Unique coupon code (String, 50 chars, not null)
- `discount_percentage`: Discount percentage (Integer, not null)
- `points_used`: Points spent to claim coupon (Integer, not null)
- `brand`: Brand for the coupon (String, 100 chars, optional)
- `category`: Category for the coupon (String, 100 chars, optional)
- `date_claimed`: Claim timestamp (DateTime, default: now)
- `is_used`: Usage status (Boolean, default: False)
- `expiry_date`: Coupon expiration date (DateTime)

### Notification
- `id`: Primary key (Integer)
- `user_id`: Foreign key to User (Integer, not null)
- `message`: Notification content (Text, not null)
- `date_created`: Creation timestamp (DateTime, default: now)
- `is_read`: Read status (Boolean, default: False)

## 🎨 Color Scheme

The application uses a professional dark theme with the following color palette:

- **Primary**: Enhanced Purple `#7e57c2`
- **Secondary**: Enhanced Royal Blue `#5c6bc0`
- **Success**: Enhanced Teal Green `#26a69a`
- **Info**: Enhanced Light Blue `#29b6f6`
- **Warning**: Enhanced Amber `#ffb300`
- **Danger**: Enhanced Red `#ef5350`
- **Dark Background**: Dark Blue `#1e1e2e`
- **Darker Background**: Even Darker Blue `#121218`
- **Card Background**: Dark Gray `#2a2a3e`

## 🧩 Functionality

### Points System
Users earn points based on donation condition:
- **Good Condition**: 15 points (clothing in excellent condition with minimal wear)
- **Fair Condition**: 10 points (clothing worn regularly, average condition)
- **Poor Condition**: 5 points (clothing worn out but still usable)

### Random Coupon System
- Coupons with random discounts (5% to 30%) based on points spent
- Coupons are specific to brands (e.g., Nike, Zara, Levi's) or categories (e.g., Shirts, Shoes, Accessories)
- Variable point requirements based on discount percentage
- Coupons are valid for 30 days from creation
- Automatically generated random 8-character codes

### Admin Panel Access
- **URL**: `/admin` or `/admin/login`
- **Default Credentials**: 
  - Username: `admin`
  - Password: `admin123`

## 🔐 Security Features

- Passwords are securely hashed using pbkdf2:sha256
- Session management with secure session handling
- Input validation and sanitization
- Protection against common web vulnerabilities
- Proper authentication checks for all protected routes

## 📱 Responsive Design

- Fully responsive layout that works on mobile, tablet, and desktop
- Adaptive components that adjust to different screen sizes
- Touch-friendly interface elements
- Optimized navigation for all devices

## 🎯 User Workflow

1. **Registration**: New users can register with username, email, and password
2. **Login**: Existing users can log in to access their accounts
3. **Donation**: Users submit clothing donations with item details
4. **Points**: Points are automatically calculated and added to user account
5. **Coupon Redemption**: Users can claim random discount coupons using points
6. **History**: Users can view their donation history and coupon collection
7. **Notifications**: Users receive updates on donation status changes

## 🎡 Admin Workflow

1. **Admin Login**: Access admin panel with default credentials
2. **Dashboard**: View system-wide statistics and recent donations
3. **Donation Review**: Review pending donations and update status (accept/reject)
4. **Management**: Monitor all donations and user activities
5. **Analytics**: Track system performance and donation trends

## 🧪 Testing

The application includes comprehensive validation at multiple levels:

- Form validation on the frontend
- Input sanitization on the backend
- Database constraints and relationships
- User authentication checks
- Session management validation

## 🚨 Troubleshooting

### Common Issues:
1. **Database not created**: Make sure to run the application once to create the database
2. **Admin login not working**: Ensure you're accessing `/admin` (not `/admin/login` directly)
3. **Text visibility issues**: The application uses enhanced contrast colors for readability
4. **Session timeout**: Sessions may expire after inactivity

### Running Issues:
1. Make sure the virtual environment is activated
2. Check that all dependencies in `requirements.txt` are installed
3. Verify that the database file is not being used by another process
4. Ensure the port 5000 is available