// ai_predict.js - AI Symptom Prediction
class HealthPredictor {
    constructor() {
        this.symptomDatabase = {
            'fever': { condition: 'Common Cold/Flu', severity: 'medium', advice: 'Rest, hydrate, monitor temperature' },
            'cough': { condition: 'Respiratory Infection', severity: 'low', advice: 'Stay hydrated, use humidifier' },
            'headache': { condition: 'Tension Headache', severity: 'low', advice: 'Rest in dark room, stay hydrated' },
            'chest pain': { condition: '⚠️ Emergency - Possible Cardiac', severity: 'high', advice: 'Seek immediate medical attention!' },
            'breathing difficulty': { condition: '⚠️ Respiratory Emergency', severity: 'high', advice: 'Emergency care required immediately' },
            'vomiting': { condition: 'Gastric Issue', severity: 'medium', advice: 'Eat light foods, stay hydrated' },
            'dizziness': { condition: 'Low Blood Pressure', severity: 'medium', advice: 'Sit down, drink water, avoid sudden movements' }
        };
    }

    analyzeSymptoms(symptomText) {
        const symptoms = symptomText.toLowerCase();
        let detectedConditions = [];
        let overallSeverity = 'low';
        let wellnessScore = 85;

        // Check each symptom in database
        for (const [symptom, data] of Object.entries(this.symptomDatabase)) {
            if (symptoms.includes(symptom)) {
                detectedConditions.push(data);
                
                // Update overall severity
                if (data.severity === 'high') overallSeverity = 'high';
                else if (data.severity === 'medium' && overallSeverity !== 'high') overallSeverity = 'medium';
                
                // Adjust wellness score
                wellnessScore -= data.severity === 'high' ? 30 : data.severity === 'medium' ? 15 : 5;
            }
        }

        // Generate final analysis
        return this.generateDiagnosis(detectedConditions, overallSeverity, wellnessScore, symptoms);
    }

    generateDiagnosis(conditions, severity, wellnessScore, originalSymptoms) {
        if (conditions.length === 0) {
            return {
                condition: 'General Discomfort',
                advice: 'Get adequate rest and monitor symptoms. Consult doctor if persistent.',
                wellness_score: Math.max(wellnessScore, 70),
                severity: 'low'
            };
        }

        const primaryCondition = conditions[0];
        let advice = primaryCondition.advice;
        
        // Add general advice
        if (severity !== 'high') {
            advice += ' Maintain hydration and get plenty of rest.';
        }

        return {
            condition: primaryCondition.condition,
            advice: advice,
            wellness_score: Math.max(wellnessScore, 40),
            severity: severity,
            detected_symptoms: conditions.length
        };
    }
}

// Initialize predictor
const healthPredictor = new HealthPredictor();

// DOM interaction
async function analyzeSymptoms() {
    const symptomText = document.getElementById('symptoms').value.trim();
    if (!symptomText) {
        alert('Please describe your symptoms');
        return;
    }

    // Show loading
    document.getElementById('result').style.display = 'block';
    document.getElementById('condition').textContent = 'Analyzing...';
    document.getElementById('advice').textContent = 'Please wait while Sofia analyzes your symptoms';
    document.getElementById('score').textContent = '--';

    // Simulate AI processing delay
    setTimeout(() => {
        const result = healthPredictor.analyzeSymptoms(symptomText);
        
        // Update UI
        document.getElementById('condition').textContent = result.condition;
        document.getElementById('advice').textContent = result.advice;
        document.getElementById('score').textContent = result.wellness_score;
        
        // Color code based on severity
        const scoreElement = document.getElementById('score');
        if (result.wellness_score >= 80) scoreElement.style.color = '#00ff00';
        else if (result.wellness_score >= 60) scoreElement.style.color = '#ffff00';
        else scoreElement.style.color = '#ff4444';

        // Voice announcement for critical conditions
        if (result.severity === 'high') {
            speakText(`Warning! ${result.condition}. ${result.advice}`);
        }
    }, 2000);
}

function speakText(text) {
    if ('speechSynthesis' in window) {
        const speech = new SpeechSynthesisUtterance(text);
        speech.rate = 0.9;
        speech.pitch = 1;
        window.speechSynthesis.speak(speech);
    }
}