// script.js

const API_BASE = 'http://localhost:8000';

function sendQuestion() {
    const question = document.getElementById('question').value;
    if (!question) return;
    fetch(`${API_BASE}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question })
    })
        .then(res => res.json())
        .then(data => {
            const messages = document.getElementById('messages');
            messages.innerHTML += `<p><strong>You:</strong> ${question}</p>`;
            messages.innerHTML += `<p><strong>Bot:</strong> ${data.response}</p>`;
            document.getElementById('question').value = '';
        })
        .catch(err => console.error(err));
}

document.addEventListener('DOMContentLoaded', function () {
    if (window.location.pathname.includes('booking.html')) {
        document.getElementById('optimizeForm').addEventListener('submit', function (e) {
            e.preventDefault();
            const budget = parseFloat(document.getElementById('budget').value);
            const guests = parseInt(document.getElementById('guests').value);
            const eventType = document.getElementById('eventType').value;
            fetch(`${API_BASE}/optimize-event`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ budget, guests, event_type: eventType })
            })
                .then(res => res.json())
                .then(data => {
                    document.getElementById('result').innerHTML = `<h3>Optimization Summary</h3><p>${data.summary}</p>`;
                })
                .catch(err => console.error(err));
        });
    }

    if (window.location.pathname.includes('dashboard.html')) {
        fetch(`${API_BASE}/metrics`)
            .then(res => res.json())
            .then(data => {
                const metricsDiv = document.getElementById('metrics');
                metricsDiv.innerHTML = `
                <p>Total Inquiries: ${data.total_inquiries}</p>
                <p>Avg Response Time: ${data.avg_response_time}s</p>
                <p>Conversion Rate: ${data.conversion_rate}%</p>
                <p>Estimated Revenue: $${data.estimated_revenue}</p>
                <p>Sales Time Saved: ${data.sales_time_saved}h</p>
            `;
            })
            .catch(err => console.error(err));
    }
});