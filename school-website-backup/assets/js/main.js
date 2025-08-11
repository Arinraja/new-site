// ===============================
// Sunrise School - Main JS File
// ===============================

// 1. Mobile Navigation Toggle
const menuToggle = document.querySelector('#menu-toggle');
const navLinks = document.querySelector('#nav-links');

menuToggle.addEventListener('click', () => {
  navLinks.classList.toggle('active');
});


// 2. Smooth Scroll for Anchor Links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function(e) {
    e.preventDefault();
    const section = document.querySelector(this.getAttribute('href'));
    if (section) {
      section.scrollIntoView({
        behavior: 'smooth'
      });
    }
  });
});


// 3. Dynamic Year in Footer
const yearSpan = document.querySelector('#current-year');
if (yearSpan) {
  yearSpan.textContent = new Date().getFullYear();
}


// 4. Admission Form Validation
const form = document.querySelector('#admission-form');

if (form) {
  form.addEventListener('submit', function(e) {
    const name = form.querySelector('[name="name"]').value.trim();
    const email = form.querySelector('[name="email"]').value.trim();
    const phone = form.querySelector('[name="phone"]').value.trim();

    if (!name || !email || !phone) {
      alert("Please fill all the required fields.");
      e.preventDefault();
    }

    // Basic email format check
    const emailPattern = /^[^ ]+@[^ ]+\.[a-z]{2,3}$/;
    if (!emailPattern.test(email)) {
      alert("Please enter a valid email address.");
      e.preventDefault();
    }

    // Basic phone check
    if (phone.length < 10) {
      alert("Please enter a valid phone number.");
      e.preventDefault();
    }
  });
}


// 5. Optional Announcement Pop-up (on page load)
window.addEventListener('load', () => {
  const popup = document.querySelector('#announcement-popup');
  if (popup) {
    popup.style.display = 'block';
    const closeBtn = popup.querySelector('.close');
    closeBtn.addEventListener('click', () => {
      popup.style.display = 'none';
    });
  }
});
