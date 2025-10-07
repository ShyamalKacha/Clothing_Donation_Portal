// Main JavaScript for Clothing Donation Portal

// Auto-dismiss alerts after 5 seconds
document.addEventListener('DOMContentLoaded', function() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        // Don't auto-dismiss danger alerts (errors)
        if (!alert.classList.contains('alert-danger')) {
            setTimeout(function() {
                const bsAlert = new bootstrap.Alert(alert);
                bsAlert.close();
            }, 5000);
        }
    });
    
    // Add confirmation for important actions
    const confirmButtons = document.querySelectorAll('[data-confirm]');
    confirmButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            const message = button.getAttribute('data-confirm');
            if (!confirm(message)) {
                e.preventDefault();
            }
        });
    });
    
    // Add hover effects to cards
    const cards = document.querySelectorAll('.card');
    cards.forEach(function(card) {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-5px)';
            this.style.boxShadow = '0 10px 20px rgba(0, 0, 0, 0.3)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
            this.style.boxShadow = '';
        });
    });
});

// Function to update progress bars dynamically
function updateProgress() {
    const progressBars = document.querySelectorAll('.progress-bar');
    progressBars.forEach(function(bar) {
        const max = parseInt(bar.getAttribute('aria-valuemax'));
        const current = parseInt(bar.getAttribute('aria-valuenow'));
        const percentage = Math.min(100, (current / max) * 100);
        bar.style.width = percentage + '%';
    });
}

// Call updateProgress when page loads
document.addEventListener('DOMContentLoaded', updateProgress);

// Function for smooth scrolling to sections
function scrollToSection(sectionId) {
    const element = document.getElementById(sectionId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}

// Form validation enhancements
document.addEventListener('DOMContentLoaded', function() {
    // Add validation to donation forms
    const donationForm = document.querySelector('form[action*="donate"]');
    if (donationForm) {
        donationForm.addEventListener('submit', function(e) {
            const itemName = document.getElementById('item_name');
            const category = document.getElementById('category');
            const condition = document.getElementById('condition');
            
            if (!itemName.value.trim()) {
                e.preventDefault();
                itemName.classList.add('is-invalid');
                alert('Please enter an item description');
                return false;
            }
            
            if (!category.value) {
                e.preventDefault();
                category.classList.add('is-invalid');
                alert('Please select a category');
                return false;
            }
            
            if (!condition.value) {
                e.preventDefault();
                condition.classList.add('is-invalid');
                alert('Please select a condition');
                return false;
            }
        });
        
        // Remove invalid class on input
        donationForm.addEventListener('input', function(e) {
            if (e.target.classList.contains('is-invalid')) {
                e.target.classList.remove('is-invalid');
            }
        });
    }
    
    // Add validation to login/register forms
    const authForms = document.querySelectorAll('form[action*="login"], form[action*="register"]');
    authForms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            const username = form.querySelector('#username');
            const password = form.querySelector('#password');
            
            if (username && !username.value.trim()) {
                e.preventDefault();
                username.classList.add('is-invalid');
                alert('Please enter a username');
                return false;
            }
            
            if (password && !password.value.trim()) {
                e.preventDefault();
                password.classList.add('is-invalid');
                alert('Please enter a password');
                return false;
            }
        });
        
        form.addEventListener('input', function(e) {
            if (e.target.classList.contains('is-invalid')) {
                e.target.classList.remove('is-invalid');
            }
        });
    });
});

// Enhanced navbar behavior
document.addEventListener('DOMContentLoaded', function() {
    const navbar = document.querySelector('.navbar');
    
    window.addEventListener('scroll', function() {
        if (window.scrollY > 50) {
            navbar.classList.add('navbar-scrolled');
        } else {
            navbar.classList.remove('navbar-scrolled');
        }
    });
});

// Add animations to stat cards
document.addEventListener('DOMContentLoaded', function() {
    const statCards = document.querySelectorAll('.stat-card');
    
    statCards.forEach(function(card, index) {
        // Add delay for staggered animation
        card.style.animationDelay = (index * 0.1) + 's';
        
        // Add hover effect
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-10px) scale(1.02)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = '';
        });
    });
});

// Enhanced button effects
document.addEventListener('DOMContentLoaded', function() {
    const buttons = document.querySelectorAll('.btn');
    
    buttons.forEach(function(button) {
        button.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-3px)';
        });
        
        button.addEventListener('mouseleave', function() {
            this.style.transform = '';
        });
        
        button.addEventListener('mousedown', function() {
            this.style.transform = 'translateY(1px)';
        });
        
        button.addEventListener('mouseup', function() {
            this.style.transform = 'translateY(-3px)';
        });
    });
});

// Notification badge updates
function updateNotificationBadge() {
    const notificationBadges = document.querySelectorAll('.notification-badge');
    notificationBadges.forEach(function(badge) {
        const count = parseInt(badge.textContent);
        if (count > 0) {
            badge.style.display = 'inline-block';
        } else {
            badge.style.display = 'none';
        }
    });
}

// Call on page load
document.addEventListener('DOMContentLoaded', updateNotificationBadge);

// Dark mode toggle (if implemented)
function toggleDarkMode() {
    const body = document.body;
    body.classList.toggle('dark-mode');
    
    // Save preference to localStorage
    if (body.classList.contains('dark-mode')) {
        localStorage.setItem('darkMode', 'enabled');
    } else {
        localStorage.setItem('darkMode', 'disabled');
    }
}

// Check for saved dark mode preference
document.addEventListener('DOMContentLoaded', function() {
    if (localStorage.getItem('darkMode') === 'enabled') {
        document.body.classList.add('dark-mode');
    }
});

// Enhanced table row highlighting
document.addEventListener('DOMContentLoaded', function() {
    const tableRows = document.querySelectorAll('tbody tr');
    
    tableRows.forEach(function(row) {
        row.addEventListener('mouseenter', function() {
            this.style.backgroundColor = 'rgba(126, 87, 194, 0.1)';
        });
        
        row.addEventListener('mouseleave', function() {
            this.style.backgroundColor = '';
        });
    });
});