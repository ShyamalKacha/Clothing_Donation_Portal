from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///donation_portal.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# User model
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    points = db.Column(db.Integer, default=0)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship to donations, coupons and notifications
    donations = db.relationship('Donation', backref='user', lazy=True)
    coupons = db.relationship('Coupon', backref='user', lazy=True)
    notifications = db.relationship('Notification', backref='user', lazy=True)

# Donation model
class Donation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    item_name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(100), nullable=False)  # e.g., shirt, pants, shoes
    condition = db.Column(db.String(50), nullable=False)  # e.g., good, fair, poor
    points_earned = db.Column(db.Integer, nullable=False)
    date_donated = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(50), default='pending')  # pending, accepted, rejected
    
# Notification model
class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    message = db.Column(db.Text, nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    is_read = db.Column(db.Boolean, default=False)

# Coupon model
class Coupon(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    code = db.Column(db.String(50), unique=True, nullable=False)
    discount_percentage = db.Column(db.Integer, nullable=False)  # e.g., 5 for 5%
    points_used = db.Column(db.Integer, nullable=False)
    brand = db.Column(db.String(100), nullable=True)  # Brand for the coupon
    category = db.Column(db.String(100), nullable=True)  # Category for the coupon
    date_claimed = db.Column(db.DateTime, default=datetime.utcnow)
    is_used = db.Column(db.Boolean, default=False)
    expiry_date = db.Column(db.DateTime)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Check if user already exists
        existing_user = User.query.filter((User.username == username) | (User.email == email)).first()
        
        if existing_user:
            flash('Username or email already exists')
        else:
            # Create new user
            hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
            new_user = User(username=username, email=email, password=hashed_password)
            db.session.add(new_user)
            db.session.commit()
            
            flash('Registration successful. Please login.')
            return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    donations = Donation.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', donations=donations)

@app.route('/donate', methods=['GET', 'POST'])
@login_required
def donate():
    if request.method == 'POST':
        item_name = request.form.get('item_name')
        category = request.form.get('category')
        condition = request.form.get('condition')
        
        # Calculate points based on condition (good=15, fair=10, poor=5)
        points_map = {'good': 15, 'fair': 10, 'poor': 5}
        points_earned = points_map.get(condition, 0)
        
        # Create donation record
        donation = Donation(
            user_id=current_user.id,
            item_name=item_name,
            category=category,
            condition=condition,
            points_earned=points_earned
        )
        
        db.session.add(donation)
        db.session.commit()
        
        # Update user points
        current_user.points += points_earned
        # Create notification
        notification = Notification(
            user_id=current_user.id,
            message=f'Donation of {item_name} successful! You earned {points_earned} points.'
        )
        db.session.add(notification)
        db.session.commit()
        
        flash(f'Donation successful! You earned {points_earned} points.')
        return redirect(url_for('dashboard'))
    
    return render_template('donate.html')

@app.route('/history')
@login_required
def history():
    donations = Donation.query.filter_by(user_id=current_user.id).order_by(Donation.date_donated.desc()).all()
    return render_template('history.html', donations=donations)

def generate_random_coupon():
    """Generate a random coupon with random discount for a brand/category"""
    import random
    
    # Define possible brands and categories
    brands = ['Levi\'s', 'Zara', 'H&M', 'GAP', 'Uniqlo', 'Nike', 'Adidas', 'Puma', 'Presto', 'Reliance Trends', 'Westside', 'Global Desi']
    categories = ['Shirts', 'Jeans', 'T-Shirts', 'Sweaters', 'Jackets', 'Shoes', 'Accessories', 'Dresses', 'Pants', 'Shorts']
    
    # Randomly decide if coupon is for a specific brand or category
    if random.choice([True, False]):
        # Brand-specific coupon
        brand = random.choice(brands)
        category = None
    else:
        # Category-specific coupon
        brand = None
        category = random.choice(categories)
    
    # Determine discount percentage based on randomness
    # Higher discounts will require more points
    discount_options = [
        (5, 50),   # 5% off for 50 points
        (10, 80),  # 10% off for 80 points
        (15, 120), # 15% off for 120 points
        (20, 150), # 20% off for 150 points
        (25, 180), # 25% off for 180 points
        (30, 200)  # 30% off for 200 points
    ]
    
    discount_percentage, points_required = random.choice(discount_options)
    
    return {
        'discount_percentage': discount_percentage,
        'points_required': points_required,
        'brand': brand,
        'category': category
    }

@app.route('/claim_coupon', methods=['GET', 'POST'])
@login_required
def claim_coupon():
    if request.method == 'POST':
        # Generate random coupon details
        coupon_info = generate_random_coupon()
        points_needed = coupon_info['points_required']
        discount_percentage = coupon_info['discount_percentage']
        brand = coupon_info['brand']
        category = coupon_info['category']
        
        if current_user.points >= points_needed:
            # Generate coupon code
            import random
            import string
            coupon_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
            
            # Create coupon
            from datetime import datetime, timedelta
            expiry_date = datetime.now() + timedelta(days=30)  # Coupon valid for 30 days
            
            coupon = Coupon(
                user_id=current_user.id,
                code=coupon_code,
                discount_percentage=discount_percentage,
                points_used=points_needed,
                brand=brand,
                category=category,
                expiry_date=expiry_date
            )
            
            db.session.add(coupon)
            current_user.points -= points_needed
            db.session.commit()
            
            # Create appropriate success message
            if brand:
                message = f'Coupon {coupon_code} claimed successfully! {discount_percentage}% discount on {brand}.'
            elif category:
                message = f'Coupon {coupon_code} claimed successfully! {discount_percentage}% discount on {category}.'
            else:
                message = f'Coupon {coupon_code} claimed successfully! {discount_percentage}% discount.'
            
            flash(message)
            return redirect(url_for('claim_coupon'))
        else:
            flash('Not enough points to claim this coupon.')
    
    # Show random coupon options based on user's points
    import random
    
    # Generate 3 random coupon options for the user to choose from
    coupon_options = []
    for _ in range(3):
        coupon_info = generate_random_coupon()
        option = {
            'points_needed': coupon_info['points_required'],
            'discount': coupon_info['discount_percentage'],
            'brand': coupon_info['brand'],
            'category': coupon_info['category'],
            'available': current_user.points >= coupon_info['points_required']
        }
        coupon_options.append(option)
    
    user_coupons = Coupon.query.filter_by(user_id=current_user.id).all()
    return render_template('claim_coupon.html', coupon_options=coupon_options, user_coupons=user_coupons)

@app.route('/admin')
def admin():
    # Placeholder for admin login
    return render_template('admin/admin_login.html')

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    # For demo purposes, we'll use a simple hardcoded admin
    # In production, this should be a proper admin user in DB
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Simple validation - in production, use proper admin user table
        if username == 'admin' and password == 'admin123':
            session['admin_logged_in'] = True
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid admin credentials')
    
    return render_template('admin/admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    
    # Get all donations
    donations = Donation.query.all()
    
    # Get stats
    total_donations = len(donations)
    pending_donations = len([d for d in donations if d.status == 'pending'])
    accepted_donations = len([d for d in donations if d.status == 'accepted'])
    rejected_donations = len([d for d in donations if d.status == 'rejected'])
    
    return render_template('admin/admin_dashboard.html', 
                          donations=donations,
                          total_donations=total_donations,
                          pending_donations=pending_donations,
                          accepted_donations=accepted_donations,
                          rejected_donations=rejected_donations)

@app.route('/admin/donations')
def admin_donations():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    
    donations = Donation.query.order_by(Donation.date_donated.desc()).all()
    return render_template('admin/donations.html', donations=donations)

@app.route('/admin/donation/<int:donation_id>/status', methods=['POST'])
def update_donation_status(donation_id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    
    donation = Donation.query.get_or_404(donation_id)
    new_status = request.form.get('status')
    
    if new_status in ['pending', 'accepted', 'rejected']:
        old_status = donation.status
        donation.status = new_status
        # Create notification for user about status change
        status_messages = {
            'accepted': f'Your donation of {donation.item_name} has been accepted!',
            'rejected': f'Sorry, your donation of {donation.item_name} has been rejected.',
            'pending': f'Your donation of {donation.item_name} status is pending review.'
        }
        
        notification = Notification(
            user_id=donation.user_id,
            message=status_messages[new_status]
        )
        db.session.add(notification)
        db.session.commit()
        flash(f'Donation status updated to {new_status}')
    
    return redirect(url_for('admin_donations'))

@app.route('/notifications')
@login_required
def notifications():
    # Mark all notifications as read
    for notification in current_user.notifications:
        notification.is_read = True
    db.session.commit()
    return render_template('notifications.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('admin'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)