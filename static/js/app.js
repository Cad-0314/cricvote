/**
 * app.js — CricVote Frontend Logic
 * ==================================
 * Handles minor UI interactions (no heavy framework needed).
 */

// ─── Page Load Animation ──────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
    // Stagger row animations in tables
    document.querySelectorAll('.data-table tbody tr').forEach((row, i) => {
        row.style.opacity = '0';
        row.style.transform = 'translateY(8px)';
        row.style.transition = `opacity 0.3s ease ${i * 0.04}s, transform 0.3s ease ${i * 0.04}s`;
        requestAnimationFrame(() => {
            row.style.opacity = '1';
            row.style.transform = 'translateY(0)';
        });
    });
});

// ─── Confirm Delete ───────────────────────────────────────────
function confirmDelete(name) {
    return confirm(`Are you sure you want to delete ${name}?`);
}

// ─── Form Validation ──────────────────────────────────────────
const playerForm = document.getElementById('playerForm');
if (playerForm) {
    playerForm.addEventListener('submit', (e) => {
        const name = document.getElementById('name').value.trim();
        if (!name) {
            e.preventDefault();
            alert('Player name is required!');
            return false;
        }
    });
}

// ─── Smooth scroll for anchor links ───────────────────────────
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });
});
