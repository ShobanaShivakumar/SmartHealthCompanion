// dashboard.js - Dashboard Charts & Data
class DashboardManager {
    constructor() {
        this.healthData = {
            sleep: [6.5, 7.0, 6.0, 7.5, 7.2, 8.0, 7.8],
            water: [1.5, 2.0, 1.8, 2.2, 1.9, 2.1, 2.0],
            steps: [4500, 5200, 3800, 6000, 4850, 5500, 5200],
            mood: [70, 80, 65, 85, 75, 90, 88],
            dates: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        };
        this.initCharts();
        this.loadRealTimeData();
    }

    initCharts() {
        // Wellness Trend Chart
        const wellnessCtx = document.getElementById('wellnessChart').getContext('2d');
        this.wellnessChart = new Chart(wellnessCtx, {
            type: 'line',
            data: {
                labels: this.healthData.dates,
                datasets: [{
                    label: 'Wellness Score',
                    data: [75, 80, 70, 85, 82, 88, 90],
                    borderColor: '#00eaff',
                    backgroundColor: 'rgba(0, 234, 255, 0.1)',
                    borderWidth: 3,
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    title: { display: true, text: 'Weekly Wellness Trend', color: '#00eaff' }
                },
                scales: {
                    y: { 
                        beginAtZero: false, 
                        min: 50,
                        max: 100,
                        grid: { color: 'rgba(255,255,255,0.1)' }
                    },
                    x: { grid: { color: 'rgba(255,255,255,0.1)' } }
                }
            }
        });

        // Health Metrics Chart
        const metricsCtx = document.getElementById('metricsChart').getContext('2d');
        this.metricsChart = new Chart(metricsCtx, {
            type: 'bar',
            data: {
                labels: ['Sleep', 'Water', 'Steps', 'Mood'],
                datasets: [{
                    label: 'Today',
                    data: [7.2, 1.8, 4850, 75],
                    backgroundColor: [
                        'rgba(255, 99, 132, 0.8)',
                        'rgba(54, 162, 235, 0.8)',
                        'rgba(255, 206, 86, 0.8)',
                        'rgba(75, 192, 192, 0.8)'
                    ],
                    borderColor: [
                        'rgb(255, 99, 132)',
                        'rgb(54, 162, 235)',
                        'rgb(255, 206, 86)',
                        'rgb(75, 192, 192)'
                    ],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    title: { display: true, text: 'Today\'s Health Metrics', color: '#00eaff' }
                },
                scales: {
                    y: { beginAtZero: true, grid: { color: 'rgba(255,255,255,0.1)' } },
                    x: { grid: { color: 'rgba(255,255,255,0.1)' } }
                }
            }
        });
    }

    loadRealTimeData() {
        // Simulate real-time data updates
        setInterval(() => {
            this.updateLiveData();
        }, 5000);

        // Initial data load
        this.updateStats();
    }

    updateLiveData() {
        // Simulate data changes
        const randomChange = (base, variation) => base + (Math.random() * variation - variation/2);
        
        // Update chart data
        this.wellnessChart.data.datasets[0].data = this.wellnessChart.data.datasets[0].data.map(
            value => Math.max(60, Math.min(95, randomChange(value, 2)))
        );
        this.wellnessChart.update();

        // Update displayed stats
        this.updateStats();
    }

    updateStats() {
        const stats = {
            sleep: (6.5 + Math.random() * 1.5).toFixed(1),
            water: (1.5 + Math.random() * 0.7).toFixed(1),
            steps: Math.floor(4000 + Math.random() * 2000),
            mood: Math.floor(70 + Math.random() * 20)
        };

        // Update DOM
        document.getElementById('sleepValue').textContent = `${stats.sleep}h`;
        document.getElementById('waterValue').textContent = `${stats.water}L`;
        document.getElementById('stepsValue').textContent = stats.steps.toLocaleString();
        document.getElementById('moodValue').textContent = this.getMoodText(stats.mood);
    }

    getMoodText(score) {
        if (score >= 85) return '😊 Excellent';
        if (score >= 70) return '🙂 Good';
        if (score >= 60) return '😐 Average';
        return '😔 Low';
    }

    logHealthData(data) {
        // Send data to backend
        fetch('/log_health', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        }).then(response => {
            if (response.ok) {
                this.updateStats();
            }
        });
    }
}

// Initialize dashboard when page loads
let dashboard;
document.addEventListener('DOMContentLoaded', function() {
    dashboard = new DashboardManager();
});