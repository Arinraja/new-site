// Courses Page JavaScript

document.addEventListener('DOMContentLoaded', function() {
    initializeCoursesPage();
});

function initializeCoursesPage() {
    initializeModal();
    initializeSearch();
    initializeFiltering();
    initializeAnimations();
}

// Modal Functionality
function initializeModal() {
    const modal = document.getElementById('courseModal');
    const closeBtn = document.querySelector('.close');
    
    if (closeBtn) {
        closeBtn.addEventListener('click', closeModal);
    }
    
    if (modal) {
        modal.addEventListener('click', function(e) {
            if (e.target === modal) {
                closeModal();
            }
        });
    }
    
    // Close modal with Escape key
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') {
            closeModal();
        }
    });
}

function showCourseDetails(courseId) {
    // This would typically fetch course details from the server
    // For now, we'll show a placeholder modal
    const modal = document.getElementById('courseModal');
    const modalContent = document.getElementById('courseModalContent');
    
    if (modal && modalContent) {
        modalContent.innerHTML = `
            <div class="course-details-modal">
                <h2><i class="fas fa-book"></i> Course Details</h2>
                <p>Loading course information...</p>
                <div class="loading-spinner">
                    <i class="fas fa-spinner fa-spin"></i>
                </div>
            </div>
        `;
        
        modal.style.display = 'block';
        
        // Simulate loading course details
        setTimeout(() => {
            modalContent.innerHTML = `
                <div class="course-details-modal">
                    <h2><i class="fas fa-book"></i> Course Details</h2>
                    <p>Course ID: ${courseId}</p>
                    <p>This would display detailed course information including syllabus, prerequisites, and more.</p>
                    <div class="modal-actions">
                        <button class="btn btn-primary" onclick="enrollCourse('${courseId}')">
                            <i class="fas fa-user-plus"></i> Enroll Now
                        </button>
                        <button class="btn btn-secondary" onclick="closeModal()">
                            <i class="fas fa-times"></i> Close
                        </button>
                    </div>
                </div>
            `;
        }, 1000);
    }
}

function showPrerequisites(prerequisites) {
    const modal = document.getElementById('courseModal');
    const modalContent = document.getElementById('courseModalContent');
    
    if (modal && modalContent) {
        modalContent.innerHTML = `
            <div class="prerequisites-modal">
                <h2><i class="fas fa-list"></i> Prerequisites</h2>
                <div class="prerequisites-content">
                    <p>${prerequisites}</p>
                </div>
                <div class="modal-actions">
                    <button class="btn btn-secondary" onclick="closeModal()">
                        <i class="fas fa-times"></i> Close
                    </button>
                </div>
            </div>
        `;
        
        modal.style.display = 'block';
    }
}

function closeModal() {
    const modal = document.getElementById('courseModal');
    if (modal) {
        modal.style.display = 'none';
    }
}

// Search Functionality
function initializeSearch() {
    const searchInput = document.querySelector('input[name="search"]');
    
    if (searchInput) {
        // Add debounced search
        let searchTimeout;
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                performSearch(this.value);
            }, 300);
        });
    }
}

function performSearch(query) {
    const courseCards = document.querySelectorAll('.course-card');
    const featuredCards = document.querySelectorAll('.featured-course-card');
    
    const allCards = [...courseCards, ...featuredCards];
    
    allCards.forEach(card => {
        const title = card.querySelector('.course-title').textContent.toLowerCase();
        const description = card.querySelector('.course-description').textContent.toLowerCase();
        
        if (title.includes(query.toLowerCase()) || description.includes(query.toLowerCase())) {
            card.style.display = 'block';
            card.style.animation = 'fadeIn 0.5s ease-in-out';
        } else {
            card.style.display = 'none';
        }
    });
    
    // Show empty state if no results
    showEmptyStateIfNeeded();
}

// Filtering Functionality
function initializeFiltering() {
    const categorySelect = document.querySelector('select[name="category"]');
    
    if (categorySelect) {
        categorySelect.addEventListener('change', function() {
            filterByCategory(this.value);
        });
    }
}

function filterByCategory(category) {
    const courseCards = document.querySelectorAll('.course-card');
    
    courseCards.forEach(card => {
        const cardCategory = card.dataset.category;
        
        if (category === '' || cardCategory === category) {
            card.style.display = 'block';
            card.style.animation = 'fadeIn 0.5s ease-in-out';
        } else {
            card.style.display = 'none';
        }
    });
    
    // Show empty state if no results
    showEmptyStateIfNeeded();
}

function showEmptyStateIfNeeded() {
    const visibleCards = document.querySelectorAll('.course-card[style*="display: block"]');
    const emptyState = document.querySelector('.empty-courses');
    
    if (visibleCards.length === 0 && emptyState) {
        emptyState.style.display = 'block';
        emptyState.innerHTML = `
            <i class="fas fa-search"></i>
            <h3>No Courses Found</h3>
            <p>Try adjusting your search criteria or filters.</p>
            <button class="btn btn-primary" onclick="clearFilters()">
                <i class="fas fa-undo"></i> Clear Filters
            </button>
        `;
    } else if (emptyState) {
        emptyState.style.display = 'none';
    }
}

function clearFilters() {
    // Reset search input
    const searchInput = document.querySelector('input[name="search"]');
    if (searchInput) {
        searchInput.value = '';
    }
    
    // Reset category filter
    const categorySelect = document.querySelector('select[name="category"]');
    if (categorySelect) {
        categorySelect.value = '';
    }
    
    // Show all cards
    const courseCards = document.querySelectorAll('.course-card');
    courseCards.forEach(card => {
        card.style.display = 'block';
        card.style.animation = 'fadeIn 0.5s ease-in-out';
    });
    
    // Hide empty state
    const emptyState = document.querySelector('.empty-courses');
    if (emptyState) {
        emptyState.style.display = 'none';
    }
}

// Animation Functions
function initializeAnimations() {
    // Make sure all course cards are visible by default
    const courseCards = document.querySelectorAll('.course-card, .featured-course-card');
    courseCards.forEach(card => {
        card.style.opacity = '1';
        card.style.transform = 'translateY(0)';
        card.style.transition = 'opacity 0.6s ease-out, transform 0.6s ease-out';
    });
    
    // Animate course cards on scroll only if they're not already visible
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting && entry.target.style.opacity !== '1') {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    // Only observe cards that are not already visible
    courseCards.forEach(card => {
        if (card.style.opacity !== '1') {
            observer.observe(card);
        }
    });
}

// Course Enrollment
function enrollCourse(courseId) {
    // This would typically send an enrollment request to the server
    showNotification('Enrollment request sent! We will contact you soon.', 'success');
    closeModal();
}

// Notification System
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.innerHTML = `
        <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'error' ? 'exclamation-circle' : 'info-circle'}"></i>
        <span>${message}</span>
    `;
    
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: white;
        color: #333;
        padding: 1rem 1.5rem;
        border-radius: 10px;
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
        display: flex;
        align-items: center;
        gap: 0.5rem;
        z-index: 10001;
        animation: slideInRight 0.3s ease-out;
        border-left: 4px solid ${type === 'success' ? '#28a745' : type === 'error' ? '#dc3545' : '#024'};
    `;
    
    document.body.appendChild(notification);
    
    // Remove notification after 3 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s ease-out';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

// Utility Functions
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Course Statistics
function updateCourseStats() {
    const totalCourses = document.querySelectorAll('.course-card').length;
    const featuredCourses = document.querySelectorAll('.featured-course-card').length;
    
    const statsElements = document.querySelectorAll('.stat span');
    if (statsElements.length >= 2) {
        statsElements[0].textContent = `${totalCourses} Courses`;
        statsElements[1].textContent = `${featuredCourses} Featured`;
    }
}

// Initialize all functionality
document.addEventListener('DOMContentLoaded', function() {
    initializeCoursesPage();
    updateCourseStats();
    
    // Add CSS animations
    const additionalStyles = document.createElement('style');
    additionalStyles.textContent = `
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        @keyframes slideInUp {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        @keyframes slideInRight {
            from { opacity: 0; transform: translateX(100%); }
            to { opacity: 1; transform: translateX(0); }
        }
        
        @keyframes slideOutRight {
            from { opacity: 1; transform: translateX(0); }
            to { opacity: 0; transform: translateX(100%); }
        }
        
        .course-card, .featured-course-card {
            opacity: 1;
            transform: translateY(0);
            transition: opacity 0.6s ease-out, transform 0.6s ease-out;
        }
        
        .loading-spinner {
            text-align: center;
            padding: 2rem;
            color: #024;
        }
        
        .modal-actions {
            display: flex;
            gap: 1rem;
            margin-top: 2rem;
        }
        
        .course-details-modal h2,
        .prerequisites-modal h2 {
            color: #024;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .prerequisites-content {
            background: #f8f9fa;
            padding: 1rem;
            border-radius: 10px;
            margin: 1rem 0;
        }
        
        .notification {
            font-weight: 500;
        }
    `;
    document.head.appendChild(additionalStyles);
}); 