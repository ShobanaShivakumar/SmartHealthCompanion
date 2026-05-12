// main.js - Global Functions & Utilities
class HealthApp {
    constructor() {
        this.currentUser = null;
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.checkAuthStatus();
        this.setupServiceWorker();
        this.initializeApp();
    }

    setupEventListeners() {
        // Global keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            // Ctrl + S for Sofia
            if (e.ctrlKey && e.key === 's') {
                e.preventDefault();
                window.location.href = '/ask_sofia';
            }
            // Ctrl + E for Emergency
            if (e.ctrlKey && e.key === 'e') {
                e.preventDefault();
                window.location.href = '/ambulance_map';
            }
        });

        // Smooth scrolling for anchor links
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                document.querySelector(this.getAttribute('href')).scrollIntoView({
                    behavior: 'smooth'
                });
            });
        });
    }

    checkAuthStatus() {
        // Check if user is logged in (simple version)
        const userEmail = localStorage.getItem('healthUser');
        if (userEmail) {
            this.currentUser = userEmail;
            this.updateUIForAuth(true);
        }
    }

    updateUIForAuth(isLoggedIn) {
        const authElements = document.querySelectorAll('.auth-only');
        const unauthElements = document.querySelectorAll('.unauth-only');
        
        if (isLoggedIn) {
            authElements.forEach(el => el.style.display = 'block');
            unauthElements.forEach(el => el.style.display = 'none');
        } else {
            authElements.forEach(el => el.style.display = 'none');
            unauthElements.forEach(el => el.style.display = 'block');
        }
    }

    setupServiceWorker() {
        if ('serviceWorker' in navigator) {
            navigator.serviceWorker.register('/sw.js')
                .then(registration => {
                    console.log('SW registered: ', registration);
                })
                .catch(registrationError => {
                    console.log('SW registration failed: ', registrationError);
                });
        }
    }

    initializeApp() {
        // Add loading animation
        this.showLoading();
        
        // Simulate app initialization
        setTimeout(() => {
            this.hideLoading();
            this.showWelcomeMessage();
        }, 1500);
    }

    showLoading() {
        const loader = document.createElement('div');
        loader.id = 'appLoader';
        loader.innerHTML = `
            <div style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(2, 11, 42, 0.9); display: flex; justify-content: center; align-items: center; z-index: 9999;">
                <div style="text-align: center;">
                    <div class="sofia-avatar" style="margin: 0 auto 20px;"></div>
                    <h3 style="color: #00eaff;">Loading Smart Health Companion</h3>
                    <p>Sofia is getting ready to assist you...</p>
                </div>
            </div>
        `;
        document.body.appendChild(loader);
    }

    hideLoading() {
        const loader = document.getElementById('appLoader');
        if (loader) loader.remove();
    }

    showWelcomeMessage() {
        // Show welcome message on first visit
        if (!localStorage.getItem('appWelcomeShown')) {
            this.showNotification('Welcome to Smart Health Companion! 🎉', 'success');
            localStorage.setItem('appWelcomeShown', 'true');
        }
    }

    // Notification system
    showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `notification ${type}`;
        notification.innerHTML = `
            <div style="position: fixed; top: 20px; right: 20px; background: ${this.getNotificationColor(type)}; color: white; padding: 15px 20px; border-radius: 10px; box-shadow: 0 0 20px rgba(0,234,255,0.3); z-index: 1000;">
                ${message}
            </div>
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.remove();
        }, 5000);
    }

    getNotificationColor(type) {
        const colors = {
            success: '#00c853',
            error: '#ff4444',
            warning: '#ff9800',
            info: '#2196f3'
        };
        return colors[type] || colors.info;
    }

    // Health data utilities
    calculateWellnessScore(healthData) {
        const weights = {
            sleep: 0.3,
            water: 0.2,
            steps: 0.25,
            mood: 0.25
        };

        let score = 0;
        
        // Sleep score (0-10 scale, 7-9 hours optimal)
        const sleepScore = Math.max(0, 10 - Math.abs(healthData.sleep - 8));
        score += sleepScore * weights.sleep * 10;

        // Water score (2-3 liters optimal)
        const waterScore = Math.min(10, healthData.water * 5);
        score += waterScore * weights.water * 10;

        // Steps score (5000-10000 steps good)
        const stepsScore = Math.min(10, healthData.steps / 1000);
        score += stepsScore * weights.steps * 10;

        // Mood score (0-100 scale)
        score += (healthData.mood / 10) * weights.mood;

        return Math.min(100, Math.round(score));
    }

    // Emergency functions
    triggerEmergency() {
        if (confirm('Are you experiencing a medical emergency?')) {
            window.location.href = '/ambulance_map';
            // Auto-call after 5 seconds if no action
            setTimeout(() => {
                if (confirm('Call emergency services (108)?')) {
                    window.open('tel:108');
                }
            }, 5000);
        }
    }

    // Data export
    exportHealthData() {
        const healthData = this.getHealthData();
        const dataStr = JSON.stringify(healthData, null, 2);
        const dataBlob = new Blob([dataStr], {type: 'application/json'});
        
        const link = document.createElement('a');
        link.href = URL.createObjectURL(dataBlob);
        link.download = 'health-data-export.json';
        link.click();
    }

    getHealthData() {
        // This would fetch from your backend
        return {
            user: this.currentUser,
            timestamp: new Date().toISOString(),
            data: {
                sleep: localStorage.getItem('sleepData') || [],
                water: localStorage.getItem('waterData') || [],
                steps: localStorage.getItem('stepsData') || [],
                mood: localStorage.getItem('moodData') || []
            }
        };
    }
}

// Global app instance
const healthApp = new HealthApp();

// Utility functions
function formatTime(date) {
    return date.toLocaleTimeString('en-IN', { 
        hour: '2-digit', 
        minute: '2-digit',
        hour12: true 
    });
}

function formatDate(date) {
    return date.toLocaleDateString('en-IN', {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    });
}

// Voice utility
function speak(text, rate = 1, pitch = 1.1) {
    if ('speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.rate = rate;
        utterance.pitch = pitch;
        window.speechSynthesis.speak(utterance);
    }
}

// Emergency SOS function (global access)
function emergencySOS() {
    healthApp.triggerEmergency();
}