// Admission Form JavaScript

let currentStep = 1;
const totalSteps = 4;

document.addEventListener('DOMContentLoaded', function() {
    initializeAdmissionForm();
});

function initializeAdmissionForm() {
    updateProgress();
    updateNavigationButtons();
    populateReviewSection();
}

// Navigation Functions
function nextStep() {
    if (validateCurrentStep()) {
        if (currentStep < totalSteps) {
            currentStep++;
            updateFormDisplay();
            updateProgress();
            updateNavigationButtons();
            populateReviewSection();
        }
    }
}

function previousStep() {
    if (currentStep > 1) {
        currentStep--;
        updateFormDisplay();
        updateProgress();
        updateNavigationButtons();
    }
}

function updateFormDisplay() {
    // Hide all steps
    const steps = document.querySelectorAll('.form-step');
    steps.forEach(step => {
        step.classList.remove('active');
    });
    
    // Show current step
    const currentStepElement = document.querySelector(`[data-step="${currentStep}"]`);
    if (currentStepElement) {
        currentStepElement.classList.add('active');
    }
}

function updateProgress() {
    const progressFill = document.getElementById('progressFill');
    const progressPercentage = (currentStep / totalSteps) * 100;
    
    if (progressFill) {
        progressFill.style.width = `${progressPercentage}%`;
    }
    
    // Update step indicators
    const steps = document.querySelectorAll('.step');
    steps.forEach((step, index) => {
        const stepNumber = index + 1;
        step.classList.remove('active', 'completed');
        
        if (stepNumber === currentStep) {
            step.classList.add('active');
        } else if (stepNumber < currentStep) {
            step.classList.add('completed');
        }
    });
}

function updateNavigationButtons() {
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    const submitBtn = document.getElementById('submitBtn');
    
    if (prevBtn) {
        prevBtn.style.display = currentStep === 1 ? 'none' : 'flex';
    }
    
    if (nextBtn) {
        nextBtn.style.display = currentStep === totalSteps ? 'none' : 'flex';
    }
    
    if (submitBtn) {
        submitBtn.style.display = currentStep === totalSteps ? 'flex' : 'none';
    }
}

// Validation Functions
function validateCurrentStep() {
    const currentStepElement = document.querySelector(`[data-step="${currentStep}"]`);
    const requiredFields = currentStepElement.querySelectorAll('input[required], select[required], textarea[required]');
    let isValid = true;
    
    // Clear previous error messages
    clearErrorMessages();
    
    requiredFields.forEach(field => {
        if (!field.value.trim()) {
            showFieldError(field, 'This field is required');
            isValid = false;
        } else {
            // Additional validation based on field type
            if (field.type === 'email' && !isValidEmail(field.value)) {
                showFieldError(field, 'Please enter a valid email address');
                isValid = false;
            }
            
            if (field.name === 'phone' && !isValidPhone(field.value)) {
                showFieldError(field, 'Please enter a valid phone number');
                isValid = false;
            }
            
            if (field.name === 'date_of_birth') {
                const age = calculateAge(field.value);
                if (age < 3 || age > 18) {
                    showFieldError(field, 'Student must be between 3 and 18 years old');
                    isValid = false;
                }
            }
        }
    });
    
    // Special validation for step 4 (terms checkbox)
    if (currentStep === 4) {
        const termsCheckbox = document.getElementById('termsCheckbox');
        if (!termsCheckbox.checked) {
            showFieldError(termsCheckbox, 'You must agree to the terms and conditions');
            isValid = false;
        }
    }
    
    return isValid;
}

function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function isValidPhone(phone) {
    const phoneRegex = /^[\+]?[1-9][\d]{0,15}$/;
    return phoneRegex.test(phone.replace(/\s/g, ''));
}

function calculateAge(birthDate) {
    const today = new Date();
    const birth = new Date(birthDate);
    let age = today.getFullYear() - birth.getFullYear();
    const monthDiff = today.getMonth() - birth.getMonth();
    
    if (monthDiff < 0 || (monthDiff === 0 && today.getDate() < birth.getDate())) {
        age--;
    }
    
    return age;
}

function showFieldError(field, message) {
    // Remove existing error
    const existingError = field.parentNode.querySelector('.field-error');
    if (existingError) {
        existingError.remove();
    }
    
    // Add new error
    const errorDiv = document.createElement('div');
    errorDiv.className = 'field-error';
    errorDiv.innerHTML = `<i class="fas fa-exclamation-circle"></i> ${message}`;
    errorDiv.style.cssText = `
        color: #dc3545;
        font-size: 0.9rem;
        margin-top: 0.25rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    `;
    
    field.parentNode.appendChild(errorDiv);
    field.style.borderColor = '#dc3545';
    
    // Scroll to error
    field.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function clearErrorMessages() {
    const errorMessages = document.querySelectorAll('.field-error');
    errorMessages.forEach(error => error.remove());
    
    // Reset border colors
    const formFields = document.querySelectorAll('input, select, textarea');
    formFields.forEach(field => {
        field.style.borderColor = '#e9ecef';
    });
}

// Review Section Functions
function populateReviewSection() {
    if (currentStep === 4) {
        // Student Information
        document.getElementById('review-student-name').textContent = 
            document.querySelector('input[name="student_name"]').value || 'Not provided';
        
        document.getElementById('review-dob').textContent = 
            document.querySelector('input[name="date_of_birth"]').value || 'Not provided';
        
        document.getElementById('review-grade').textContent = 
            document.querySelector('select[name="grade_applying"]').value || 'Not provided';
        
        document.getElementById('review-previous-school').textContent = 
            document.querySelector('input[name="previous_school"]').value || 'Not provided';
        
        // Parent Information
        document.getElementById('review-parent-name').textContent = 
            document.querySelector('input[name="parent_name"]').value || 'Not provided';
        
        document.getElementById('review-email').textContent = 
            document.querySelector('input[name="email"]').value || 'Not provided';
        
        document.getElementById('review-phone').textContent = 
            document.querySelector('input[name="phone"]').value || 'Not provided';
        
        document.getElementById('review-address').textContent = 
            document.querySelector('textarea[name="address"]').value || 'Not provided';
        
        // Additional Information
        document.getElementById('review-additional-info').textContent = 
            document.querySelector('textarea[name="additional_info"]').value || 'Not provided';
    }
}

// Form Submission
function submitForm() {
    if (validateCurrentStep()) {
        // Show loading state
        const submitBtn = document.getElementById('submitBtn');
        const originalText = submitBtn.innerHTML;
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Submitting...';
        submitBtn.disabled = true;
        
        // Submit the form
        document.getElementById('admissionForm').submit();
    }
}

// Auto-save functionality
function autoSave() {
    const formData = new FormData(document.getElementById('admissionForm'));
    const data = {};
    
    for (let [key, value] of formData.entries()) {
        data[key] = value;
    }
    
    localStorage.setItem('admissionFormData', JSON.stringify(data));
}

function loadAutoSavedData() {
    const savedData = localStorage.getItem('admissionFormData');
    if (savedData) {
        const data = JSON.parse(savedData);
        
        Object.keys(data).forEach(key => {
            const field = document.querySelector(`[name="${key}"]`);
            if (field) {
                field.value = data[key];
            }
        });
    }
}

// Form field change listeners
function initializeFormListeners() {
    const formFields = document.querySelectorAll('input, select, textarea');
    
    formFields.forEach(field => {
        field.addEventListener('change', autoSave);
        field.addEventListener('blur', autoSave);
    });
    
    // Load auto-saved data on page load
    loadAutoSavedData();
}

// Character counter for textarea
function initializeCharacterCounters() {
    const textareas = document.querySelectorAll('textarea');
    
    textareas.forEach(textarea => {
        const maxLength = textarea.getAttribute('maxlength');
        if (maxLength) {
            const counter = document.createElement('div');
            counter.className = 'char-counter';
            counter.style.cssText = `
                font-size: 0.8rem;
                color: #666;
                text-align: right;
                margin-top: 0.25rem;
            `;
            
            textarea.parentNode.appendChild(counter);
            
            function updateCounter() {
                const remaining = maxLength - textarea.value.length;
                counter.textContent = `${remaining} characters remaining`;
                counter.style.color = remaining < 50 ? '#dc3545' : '#666';
            }
            
            textarea.addEventListener('input', updateCounter);
            updateCounter();
        }
    });
}

// Enhanced form validation with real-time feedback
function initializeRealTimeValidation() {
    const formFields = document.querySelectorAll('input, select, textarea');
    
    formFields.forEach(field => {
        field.addEventListener('blur', function() {
            validateField(this);
        });
        
        field.addEventListener('input', function() {
            clearFieldError(this);
        });
    });
}

function validateField(field) {
    const value = field.value.trim();
    
    if (field.hasAttribute('required') && !value) {
        showFieldError(field, 'This field is required');
        return false;
    }
    
    if (field.type === 'email' && value && !isValidEmail(value)) {
        showFieldError(field, 'Please enter a valid email address');
        return false;
    }
    
    if (field.name === 'phone' && value && !isValidPhone(value)) {
        showFieldError(field, 'Please enter a valid phone number');
        return false;
    }
    
    return true;
}

function clearFieldError(field) {
    const error = field.parentNode.querySelector('.field-error');
    if (error) {
        error.remove();
    }
    field.style.borderColor = '#e9ecef';
}

// Keyboard navigation
function initializeKeyboardNavigation() {
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Enter' && e.target.tagName !== 'TEXTAREA') {
            e.preventDefault();
            nextStep();
        }
        
        if (e.key === 'Escape') {
            previousStep();
        }
    });
}

// Form reset functionality
function resetForm() {
    if (confirm('Are you sure you want to reset the form? All entered data will be lost.')) {
        document.getElementById('admissionForm').reset();
        localStorage.removeItem('admissionFormData');
        currentStep = 1;
        updateFormDisplay();
        updateProgress();
        updateNavigationButtons();
        clearErrorMessages();
    }
}

// Initialize all functionality
document.addEventListener('DOMContentLoaded', function() {
    initializeAdmissionForm();
    initializeFormListeners();
    initializeCharacterCounters();
    initializeRealTimeValidation();
    initializeKeyboardNavigation();
    
    // Add reset button functionality
    const resetBtn = document.createElement('button');
    resetBtn.type = 'button';
    resetBtn.className = 'btn btn-secondary';
    resetBtn.innerHTML = '<i class="fas fa-undo"></i> Reset Form';
    resetBtn.onclick = resetForm;
    
    const formNavigation = document.querySelector('.form-navigation');
    if (formNavigation) {
        formNavigation.appendChild(resetBtn);
    }
});

// Add CSS for additional styling
const additionalStyles = document.createElement('style');
additionalStyles.textContent = `
    .field-error {
        animation: shake 0.5s ease-in-out;
    }
    
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-5px); }
        75% { transform: translateX(5px); }
    }
    
    .char-counter {
        font-size: 0.8rem;
        color: #666;
        text-align: right;
        margin-top: 0.25rem;
    }
    
    .form-step {
        transition: all 0.3s ease;
    }
    
    .btn:disabled {
        opacity: 0.6;
        cursor: not-allowed;
    }
    
    .btn i.fa-spin {
        animation: spin 1s linear infinite;
    }
    
    @keyframes spin {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
`;
document.head.appendChild(additionalStyles); 