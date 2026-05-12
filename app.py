from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from functools import wraps
import random
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = "smart_health_companion_secret_2024"

# ==================== CONFIGURATION ====================

# Mock user database (in production, use real database)
users = {
    'user@health.com': {
        'password': '1234',
        'name': 'Health User',
        'avatar': '👤'
    },
    'admin@health.com': {
        'password': 'admin123', 
        'name': 'Admin User',
        'avatar': '👨‍💼'
    }
}

# ==================== LOGIN REQUIRED DECORATOR ====================

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('user'):
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ==================== AUTHENTICATION ROUTES ====================

@app.route('/')
def index():
    # If user is already logged in, redirect to dashboard
    if session.get('user'):
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    # If user is already logged in, redirect to dashboard
    if session.get('user'):
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        # Check credentials
        if email in users and users[email]['password'] == password:
            session['user'] = {
                'email': email,
                'name': users[email]['name'],
                'avatar': users[email]['avatar']
            }
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error="Invalid email or password")
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if session.get('user'):
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        
        # Basic validation
        if password != confirm_password:
            return render_template('register.html', error="Passwords don't match")
        
        if email in users:
            return render_template('register.html', error="Email already registered")
        
        # Add new user
        users[email] = {
            'password': password,
            'name': name,
            'avatar': '👤'
        }
        
        # Auto-login after registration
        session['user'] = {
            'email': email,
            'name': name,
            'avatar': '👤'
        }
        
        return redirect(url_for('dashboard'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

# ==================== PROTECTED APPLICATION ROUTES ====================

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', user=session.get('user'))

@app.route('/ask_sofia')
@login_required
def ask_sofia():
    return render_template('ask_sofia.html', user=session.get('user'))

@app.route('/symptom_analysis')
@login_required
def symptom_analysis():
    return render_template('symptom_analysis.html', user=session.get('user'))

@app.route('/ambulance_map')
@login_required
def ambulance_map():
    return render_template('ambulance_map.html', user=session.get('user'))

@app.route('/health_tracker')
@login_required
def health_tracker():
    return render_template('health_tracker.html', user=session.get('user'))

@app.route('/medication')
@login_required
def medication():
    return render_template('medication.html', user=session.get('user'))

@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html', user=session.get('user'))

# ==================== API ROUTES (PROTECTED) ====================

@app.route('/chat', methods=['POST'])
@login_required
def chat():
    user_message = request.json.get("message", "").lower().strip()
    
    print(f"🤖 User {session.get('user', {}).get('name')} said: {user_message}")
    
    # Enhanced Sofia AI Knowledge Base
    responses = {
        # Greetings
        "hi": "Hello! I'm Sofia, your AI health companion! 💙 How are you feeling today?",
        "hello": "Hi there! I'm Sofia - ready to help with your health questions!",
        "hey": "Hey! 👋 How can I assist with your health today?",
        "good morning": "Good morning! 🌞 Ready for a healthy day?",
        "good afternoon": "Good afternoon! 😊 How's your day going?",
        "good evening": "Good evening! 🌙 How are you feeling?",
        
        # Common symptoms
        "tired": "😴 Feeling tired? Make sure you're getting 7-9 hours of sleep, staying hydrated, and eating balanced meals. Try a short walk for energy!",
        "headache": "🤕 Headaches can be due to stress, dehydration, or eye strain. Drink water, rest in a quiet room, and consider a warm compress.",
        "fever": "🌡️ If you have fever, rest well, stay hydrated, and monitor your temperature. If it's above 102°F or lasts more than 3 days, see a doctor.",
        "stress": "😌 Stress is common! Try deep breathing: Inhale 4 seconds, hold 4, exhale 6 seconds. Short walks and calming music can also help!",
        "anxiety": "🧘 For anxiety, try the 5-4-3-2-1 method: Name 5 things you see, 4 you can touch, 3 you hear, 2 you smell, 1 you taste.",
        "cough": "🤧 Cough could be from allergies or mild infection. Stay hydrated, use a humidifier, and avoid irritants like smoke.",
        "cold": "🥶 For cold symptoms, rest, drink warm fluids, and use saline nasal spray. Vitamin C can help boost your immunity!",
        "sore throat": "🗣️ Sore throat? Try warm salt water gargles, honey lemon tea, and stay hydrated. Avoid cold drinks.",
        
        # Sleep related
        "can't sleep": "😴 Having trouble sleeping? Try a bedtime routine: no screens 1 hour before bed, read a book, and keep your room cool and dark.",
        "insomnia": "🌙 For insomnia, maintain consistent sleep times, avoid caffeine after 2 PM, and try relaxation techniques before bed.",
        "sleep": "💤 Aim for 7-9 hours of quality sleep. Create a dark, quiet environment and avoid screens before bedtime.",
        
        # Diet & Nutrition
        "diet": "🥗 Focus on balanced meals with protein, complex carbs, and healthy fats. Include colorful fruits and vegetables!",
        "weight loss": "⚖️ For healthy weight loss: portion control, regular exercise, and balanced nutrition. Avoid crash diets!",
        "healthy food": "🍎 Include fruits, vegetables, lean proteins, and whole grains. Try to eat a rainbow of colors each day!",
        "water": "💧 Drink 2-3 liters of water daily. Carry a water bottle and set reminders to stay hydrated!",
        
        # Exercise & Fitness
        "exercise": "🏃 30 minutes of daily activity improves health! Start with walking, cycling, or home workouts.",
        "workout": "💪 Mix cardio, strength training, and flexibility exercises. Listen to your body and rest when needed!",
        "yoga": "🧘 Yoga is great for flexibility and stress relief! Try beginner poses like mountain, downward dog, and child's pose.",
        
        # Mental Health
        "depression": "💙 If you're feeling depressed, talk to someone you trust. Professional help is available and effective.",
        "mental health": "🧠 Mental health is as important as physical health. Practice self-care, stay connected, and don't hesitate to seek help.",
        "meditation": "🕉️ Meditation reduces stress! Start with 5 minutes daily, focus on your breath, and be kind to your wandering mind.",
        
        # Emergency & Serious
        "chest pain": "🚨 CHEST PAIN CAN BE SERIOUS! Please seek immediate medical attention or call emergency services!",
        "can't breathe": "🚨 DIFFICULTY BREATHING IS AN EMERGENCY! Call for medical help immediately!",
        "emergency": "🚨 If this is a medical emergency, please go to the Emergency Map page or call local emergency services immediately!",
        
        # General Health
        "healthy": "🌟 Great! Maintain your healthy habits: balanced diet, regular exercise, good sleep, and stress management.",
        "unwell": "🤒 Sorry you're feeling unwell. Rest, stay hydrated, and monitor your symptoms. Consult a doctor if they worsen.",
        "sick": "🤧 Get plenty of rest, drink fluids, and eat light meals. If symptoms persist, please see a healthcare provider.",
        
        # Medications
        "medicine": "💊 Always take medications as prescribed. Never self-medicate without professional advice.",
        "pain": "🩹 For minor pain, rest and over-the-counter pain relief may help. For severe pain, consult a doctor.",
        
        # Goodbyes
        "bye": "Goodbye! Take care of your health! 🌸 Sofia is always here when you need me.",
        "thank you": "You're welcome! 😊 Remember, I'm here anytime you need health advice or support.",
        "thanks": "Anytime! 💙 Stay healthy and don't hesitate to ask if you need more help!",
    }
    
    # Enhanced matching logic
    reply = "I'm here to help with your health! 💙 Try asking me about symptoms, exercise, diet, sleep, or mental wellness."
    
    # Check for exact matches first
    if user_message in responses:
        reply = responses[user_message]
    else:
        # Check for partial matches
        for key, response in responses.items():
            if key in user_message:
                reply = response
                break
        else:
            # Smart fallback based on keywords
            if any(word in user_message for word in ['hurt', 'pain', 'ache']):
                reply = "🤕 For pain management, rest the area, use ice packs for swelling, or warm compresses for stiffness. If severe, see a doctor."
            elif any(word in user_message for word in ['eat', 'food', 'diet', 'nutrition']):
                reply = "🥗 Focus on balanced nutrition: proteins, whole grains, fruits, and vegetables. Avoid processed foods and stay hydrated!"
            elif any(word in user_message for word in ['exercise', 'workout', 'gym', 'fitness']):
                reply = "🏃 Regular exercise boosts mood and health! Aim for 150 minutes of moderate activity weekly. Start slow and build up!"
            elif any(word in user_message for word in ['sleep', 'tired', 'fatigue', 'energy']):
                reply = "😴 Quality sleep is crucial! Aim for 7-9 hours, maintain a consistent schedule, and create a relaxing bedtime routine."
            elif any(word in user_message for word in ['stress', 'anxious', 'worry', 'calm']):
                reply = "😌 For stress relief: deep breathing, short walks, listening to music, or talking to friends can help significantly."
    
    print(f"🤖 Sofia replies: {reply}")
    return jsonify({"reply": reply})

@app.route('/analyze_symptoms', methods=['POST'])
@login_required
def analyze_symptoms():
    data = request.get_json()
    symptoms_text = data.get("symptoms", "").lower().strip()
    
    print(f"🔍 User {session.get('user', {}).get('name')} analyzing symptoms: {symptoms_text}")
    
    if not symptoms_text:
        return jsonify({
            "condition": "No symptoms provided",
            "advice": "Please describe your symptoms for analysis.",
            "wellness_score": 50,
            "severity": "low",
            "recommendation": "Provide symptom details",
            "symptom_breakdown": []
        })
    
    # Enhanced symptom database with weights and patterns
    symptom_patterns = {
        # Respiratory & Common Illnesses
        'common_cold': {
            'keywords': ['fever', 'cough', 'sneezing', 'runny nose', 'congestion', 'sore throat', 'mild headache'],
            'condition': "Common Cold",
            'advice': "Rest, stay hydrated, use saline nasal spray. Over-the-counter cold medicine may help. Usually resolves in 7-10 days.",
            'severity': 'low',
            'wellness_base': 70
        },
        'flu': {
            'keywords': ['high fever', 'body aches', 'chills', 'fatigue', 'headache', 'dry cough', 'sore throat'],
            'condition': "Influenza (Flu)",
            'advice': "Rest, hydrate, take fever reducers. Consider antiviral medication if caught early. See doctor if symptoms worsen.",
            'severity': 'medium',
            'wellness_base': 60
        },
        'covid': {
            'keywords': ['fever', 'cough', 'loss of taste', 'loss of smell', 'shortness of breath', 'fatigue'],
            'condition': "Possible COVID-19",
            'advice': "Isolate immediately, get tested. Rest, monitor oxygen levels. Seek emergency care for breathing difficulties.",
            'severity': 'medium',
            'wellness_base': 55
        },
        
        # Headaches & Neurological
        'tension_headache': {
            'keywords': ['headache', 'pressure', 'tightness', 'stress', 'neck pain'],
            'condition': "Tension Headache",
            'advice': "Rest in quiet room, warm compress on neck, stay hydrated. Over-the-counter pain relief may help.",
            'severity': 'low',
            'wellness_base': 75
        },
        'migraine': {
            'keywords': ['migraine', 'throbbing pain', 'sensitivity to light', 'nausea', 'aura', 'visual disturbances'],
            'condition': "Migraine",
            'advice': "Rest in dark room, avoid triggers. Prescription medication may be needed. Track triggers for prevention.",
            'severity': 'medium',
            'wellness_base': 65
        },
        
        # Gastrointestinal
        'food_poisoning': {
            'keywords': ['vomiting', 'diarrhea', 'stomach cramps', 'nausea', 'fever', 'after eating'],
            'condition': "Food Poisoning",
            'advice': "Stay hydrated with electrolyte solutions, eat bland foods (BRAT diet). Rest and avoid dairy.",
            'severity': 'medium',
            'wellness_base': 60
        },
        'stomach_flu': {
            'keywords': ['vomiting', 'diarrhea', 'stomach pain', 'nausea', 'low grade fever'],
            'condition': "Viral Gastroenteritis",
            'advice': "Hydrate with clear fluids, rest, BRAT diet. Wash hands frequently to prevent spread.",
            'severity': 'medium',
            'wellness_base': 65
        },
        
        # Emergency Conditions
        'heart_attack': {
            'keywords': ['chest pain', 'shortness of breath', 'pain radiating to arm', 'nausea', 'sweating'],
            'condition': "🚨 POSSIBLE HEART ATTACK",
            'advice': "CALL EMERGENCY SERVICES IMMEDIATELY! Do not drive yourself. Chew aspirin if available and not allergic.",
            'severity': 'critical',
            'wellness_base': 20
        },
        'stroke': {
            'keywords': ['face drooping', 'arm weakness', 'speech difficulty', 'sudden confusion', 'vision problems'],
            'condition': "🚨 POSSIBLE STROKE",
            'advice': "CALL EMERGENCY SERVICES IMMEDIATELY! Time is critical. Note when symptoms started.",
            'severity': 'critical',
            'wellness_base': 20
        },
        
        # General & Fatigue
        'dehydration': {
            'keywords': ['thirst', 'dry mouth', 'fatigue', 'dark urine', 'dizziness'],
            'condition': "Dehydration",
            'advice': "Drink water immediately, electrolyte solutions if severe. Rest in cool place.",
            'severity': 'low',
            'wellness_base': 65
        },
        'fatigue': {
            'keywords': ['tired', 'fatigue', 'low energy', 'exhaustion', 'sleepy'],
            'condition': "Fatigue/Low Energy",
            'advice': "Ensure 7-9 hours sleep, balanced diet, regular exercise. Check iron and vitamin levels.",
            'severity': 'low',
            'wellness_base': 70
        }
    }
    
    # Analyze symptoms and calculate matches
    analysis_results = []
    detected_symptoms = []
    
    for condition_id, pattern in symptom_patterns.items():
        match_score = 0
        matched_keywords = []
        
        for keyword in pattern['keywords']:
            if keyword in symptoms_text:
                match_score += 1
                matched_keywords.append(keyword)
        
        if match_score > 0:
            analysis_results.append({
                'condition_id': condition_id,
                'condition': pattern['condition'],
                'advice': pattern['advice'],
                'severity': pattern['severity'],
                'match_score': match_score,
                'matched_keywords': matched_keywords,
                'wellness_base': pattern['wellness_base']
            })
            detected_symptoms.extend(matched_keywords)
    
    # Remove duplicate symptoms
    detected_symptoms = list(set(detected_symptoms))
    
    # Sort by match score (highest first) and severity
    analysis_results.sort(key=lambda x: (x['match_score'], 1 if x['severity'] in ['critical', 'high'] else 0), reverse=True)
    
    # Determine primary condition
    if analysis_results:
        primary_condition = analysis_results[0]
        
        # Adjust wellness score based on severity
        severity_penalty = {
            'low': 0,
            'medium': -10,
            'high': -25,
            'critical': -40
        }
        
        wellness_score = max(20, primary_condition['wellness_base'] + severity_penalty.get(primary_condition['severity'], 0))
        
        # Add symptom insights
        symptom_insights = generate_symptom_insights(detected_symptoms)
        
        response = {
            "condition": primary_condition['condition'],
            "advice": primary_condition['advice'],
            "wellness_score": wellness_score,
            "severity": primary_condition['severity'],
            "confidence": f"{min(95, primary_condition['match_score'] * 15)}%",
            "detected_symptoms": detected_symptoms,
            "symptom_insights": symptom_insights,
            "recommendation": get_recommendation(primary_condition['severity']),
            "related_conditions": [result['condition'] for result in analysis_results[1:4]] if len(analysis_results) > 1 else []
        }
        
    else:
        # No specific condition matched
        symptom_insights = generate_symptom_insights(symptoms_text.split())
        response = {
            "condition": "General Discomfort",
            "advice": "Get adequate rest, maintain hydration, and monitor symptoms. Consult healthcare provider if symptoms persist or worsen.",
            "wellness_score": random.randint(70, 85),
            "severity": "low",
            "confidence": "60%",
            "detected_symptoms": detected_symptoms,
            "symptom_insights": symptom_insights,
            "recommendation": "Monitor and rest",
            "related_conditions": []
        }
    
    print(f"🎯 Diagnosis: {response['condition']} (Severity: {response['severity']})")
    return jsonify(response)

def generate_symptom_insights(symptoms):
    """Generate intelligent insights about symptoms"""
    insights = []
    
    symptom_insight_map = {
        'fever': "Monitor temperature regularly. Fever helps fight infection but should be managed if too high.",
        'cough': "Stay hydrated to soothe throat. Coughing clears airways but persistent cough needs evaluation.",
        'headache': "Ensure proper hydration and rest. Identify potential triggers like stress or eye strain.",
        'fatigue': "Balance activity with rest. Chronic fatigue may indicate underlying issues.",
        'nausea': "Eat small, bland meals. Stay hydrated with small sips of water.",
        'chest pain': "Never ignore chest pain. Always seek medical evaluation for proper diagnosis.",
        'shortness of breath': "Rest immediately. Breathing difficulties require prompt medical attention.",
        'dizziness': "Sit or lie down immediately. Rise slowly from sitting/lying positions."
    }
    
    for symptom in symptoms:
        if symptom in symptom_insight_map:
            insights.append(f"{symptom.title()}: {symptom_insight_map[symptom]}")
    
    if not insights:
        insights = ["Describe specific symptoms for more detailed insights."]
    
    return insights

def get_recommendation(severity):
    """Get appropriate recommendation based on severity"""
    recommendations = {
        'critical': "🚨 EMERGENCY - Seek immediate medical attention!",
        'high': "🩺 Urgent - See doctor within 24 hours",
        'medium': "💊 Consult healthcare provider soon",
        'low': "🏠 Self-care at home, monitor symptoms"
    }
    return recommendations.get(severity, "Monitor symptoms")

# ==================== HEALTH DATA API ROUTES ====================

@app.route('/api/health_data', methods=['POST'])
@login_required
def save_health_data():
    """Save health tracking data"""
    try:
        data = request.get_json()
        # In a real app, you would save to database with user_id
        print(f"💾 Saving health data for user {session.get('user', {}).get('name')}: {data}")
        return jsonify({'status': 'success', 'message': 'Health data saved'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

@app.route('/api/medication', methods=['POST'])
@login_required
def save_medication():
    """Save medication data"""
    try:
        data = request.get_json()
        print(f"💊 Saving medication data for user {session.get('user', {}).get('name')}: {data}")
        return jsonify({'status': 'success', 'message': 'Medication saved'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

# ==================== PUBLIC ROUTES (No login required) ====================

@app.route('/about')
def about():
    """Public about page"""
    return render_template('about.html')

@app.route('/features')
def features():
    """Public features page"""
    return render_template('features.html')

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

# ==================== APPLICATION START ====================

if __name__ == "__main__":
    print("🚀 Starting Smart Health Companion...")
    print("📍 Available Routes:")
    print("   /login              - Login page")
    print("   /register           - Registration page") 
    print("   /dashboard          - Main dashboard (protected)")
    print("   /ask_sofia          - AI Health Assistant (protected)")
    print("   /symptom_analysis   - Symptom checker (protected)")
    print("   /ambulance_map      - Emergency services (protected)")
    print("   /health_tracker     - Health metrics tracker (protected)")
    print("   /medication         - Medication tracker (protected)")
    print("   /profile            - User profile (protected)")
   
    
    app.run(debug=True, port=5000)