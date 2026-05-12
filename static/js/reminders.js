document.getElementById('reminderForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const medicine = document.getElementById('medicine').value;
    const time = document.getElementById('time').value;
    
    const response = await fetch('/add_reminder', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({medicine, time})
    });
    
    if (response.ok) {
        loadReminders();
        document.getElementById('medicine').value = '';
        alert('Reminder set successfully!');
    }
});

async function loadReminders() {
    const response = await fetch('/get_reminders');
    const reminders = await response.json();
    
    const list = document.getElementById('remindersList');
    list.innerHTML = reminders.map(r => `
        <div class="glass-card" style="margin: 10px 0; padding: 15px;">
            <strong>${r.medicine}</strong> - ${r.time}
        </div>
    `).join('');
}

// Load reminders on page load
loadReminders();