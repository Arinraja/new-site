// Gallery JavaScript Functionality

document.addEventListener('DOMContentLoaded', function() {
    initializeGallery();
});

function initializeGallery() {
    // Initialize view controls
    initializeViewControls();
    
    // Initialize filter controls
    initializeFilterControls();
    
    // Initialize sort controls
    initializeSortControls();
    
    // Initialize lightbox
    initializeLightbox();
    
    // Add loading animations
    addLoadingAnimations();
}

// View Controls
function initializeViewControls() {
    const viewButtons = document.querySelectorAll('.view-btn');
    const galleryGrid = document.getElementById('galleryGrid');
    
    viewButtons.forEach(button => {
        button.addEventListener('click', function() {
            // Remove active class from all buttons
            viewButtons.forEach(btn => btn.classList.remove('active'));
            
            // Add active class to clicked button
            this.classList.add('active');
            
            // Get view type
            const viewType = this.dataset.view;
            
            // Apply view type to gallery grid
            applyViewType(viewType);
        });
    });
}

function applyViewType(viewType) {
    const galleryGrid = document.getElementById('galleryGrid');
    
    // Remove existing view classes
    galleryGrid.classList.remove('grid', 'masonry', 'list');
    
    // Add new view class
    galleryGrid.classList.add(viewType);
    
    // Add animation effect
    galleryGrid.style.opacity = '0';
    setTimeout(() => {
        galleryGrid.style.opacity = '1';
    }, 300);
}

// Filter Controls
function initializeFilterControls() {
    const filterSelect = document.getElementById('categoryFilter');
    
    if (filterSelect) {
        filterSelect.addEventListener('change', function() {
            const selectedCategory = this.value;
            filterGalleryItems(selectedCategory);
        });
    }
}

function filterGalleryItems(category) {
    const galleryItems = document.querySelectorAll('.gallery-item');
    
    galleryItems.forEach(item => {
        const itemCategory = item.dataset.category;
        
        if (category === '' || itemCategory === category) {
            item.style.display = 'block';
            item.style.animation = 'fadeIn 0.5s ease-in-out';
        } else {
            item.style.display = 'none';
        }
    });
    
    // Show empty message if no items visible
    showEmptyMessage();
}

function showEmptyMessage() {
    const visibleItems = document.querySelectorAll('.gallery-item[style*="display: block"]');
    const emptyMessage = document.querySelector('.empty-gallery');
    
    if (visibleItems.length === 0 && emptyMessage) {
        emptyMessage.style.display = 'block';
    } else if (emptyMessage) {
        emptyMessage.style.display = 'none';
    }
}

// Sort Controls
function initializeSortControls() {
    const sortButtons = document.querySelectorAll('.sort-btn');
    
    sortButtons.forEach(button => {
        button.addEventListener('click', function() {
            // Remove active class from all buttons
            sortButtons.forEach(btn => btn.classList.remove('active'));
            
            // Add active class to clicked button
            this.classList.add('active');
            
            // Get sort type
            const sortType = this.dataset.sort;
            
            // Apply sorting
            sortGalleryItems(sortType);
        });
    });
}

function sortGalleryItems(sortType) {
    const galleryGrid = document.getElementById('galleryGrid');
    const galleryItems = Array.from(galleryGrid.querySelectorAll('.gallery-item'));
    
    // Sort items based on date
    galleryItems.sort((a, b) => {
        const dateA = new Date(a.dataset.date);
        const dateB = new Date(b.dataset.date);
        
        if (sortType === 'newest') {
            return dateB - dateA;
        } else {
            return dateA - dateB;
        }
    });
    
    // Re-append sorted items
    galleryItems.forEach(item => {
        galleryGrid.appendChild(item);
    });
    
    // Add animation effect
    galleryItems.forEach((item, index) => {
        item.style.animationDelay = `${index * 0.1}s`;
        item.style.animation = 'slideInUp 0.5s ease-out';
    });
}

// Lightbox Functionality
function initializeLightbox() {
    // Close lightbox when clicking outside
    const lightboxModal = document.getElementById('lightboxModal');
    const closeLightbox = document.querySelector('.close-lightbox');
    
    if (lightboxModal) {
        lightboxModal.addEventListener('click', function(e) {
            if (e.target === lightboxModal) {
                closeLightboxModal();
            }
        });
    }
    
    if (closeLightbox) {
        closeLightbox.addEventListener('click', closeLightboxModal);
    }
    
    // Close lightbox with Escape key
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') {
            closeLightboxModal();
        }
    });
}

function openLightbox(imageUrl, title) {
    const lightboxModal = document.getElementById('lightboxModal');
    const lightboxImage = document.getElementById('lightboxImage');
    const lightboxTitle = document.getElementById('lightboxTitle');
    
    if (lightboxModal && lightboxImage && lightboxTitle) {
        lightboxImage.src = imageUrl;
        lightboxTitle.textContent = title;
        lightboxModal.style.display = 'block';
        
        // Add fade-in animation
        lightboxModal.style.opacity = '0';
        setTimeout(() => {
            lightboxModal.style.opacity = '1';
        }, 10);
    }
}

function closeLightboxModal() {
    const lightboxModal = document.getElementById('lightboxModal');
    
    if (lightboxModal) {
        lightboxModal.style.opacity = '0';
        setTimeout(() => {
            lightboxModal.style.display = 'none';
        }, 300);
    }
}

// Share Image Functionality
function shareImage(imageUrl, title) {
    if (navigator.share) {
        navigator.share({
            title: title,
            text: 'Check out this image from M.N.R.I. High School',
            url: window.location.href
        });
    } else {
        // Fallback for browsers that don't support Web Share API
        copyToClipboard(window.location.href);
        showNotification('Link copied to clipboard!');
    }
}

// Show Image Info Functionality
function showImageInfo(title, description) {
    const modal = document.getElementById('courseModal');
    const modalContent = document.getElementById('courseModalContent');
    
    if (modal && modalContent) {
        modalContent.innerHTML = `
            <div class="image-info-modal">
                <h2><i class="fas fa-image"></i> ${title}</h2>
                <div class="image-info-content">
                    <div class="placeholder-image-large">
                        <i class="fas fa-image"></i>
                        <span>${title}</span>
                    </div>
                    <div class="image-description">
                        <p>${description || 'No description available.'}</p>
                    </div>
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

function copyToClipboard(text) {
    const textarea = document.createElement('textarea');
    textarea.value = text;
    document.body.appendChild(textarea);
    textarea.select();
    document.execCommand('copy');
    document.body.removeChild(textarea);
}

function showNotification(message) {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = 'notification';
    notification.textContent = message;
    
    // Style the notification
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: #024;
        color: white;
        padding: 1rem 2rem;
        border-radius: 25px;
        z-index: 10000;
        animation: slideInRight 0.3s ease-out;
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

// Loading Animations
function addLoadingAnimations() {
    const galleryItems = document.querySelectorAll('.gallery-item');
    
    // Add loading class initially
    galleryItems.forEach(item => {
        item.classList.add('loading');
    });
    
    // Remove loading class when images are loaded
    galleryItems.forEach(item => {
        const img = item.querySelector('img');
        if (img) {
            img.addEventListener('load', function() {
                item.classList.remove('loading');
            });
            
            img.addEventListener('error', function() {
                item.classList.remove('loading');
                // Add placeholder for failed images
                this.src = 'data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" width="300" height="200" viewBox="0 0 300 200"><rect width="300" height="200" fill="%23f0f0f0"/><text x="150" y="100" text-anchor="middle" fill="%23999" font-family="Arial" font-size="16">Image not available</text></svg>';
            });
        }
    });
}

// Lazy Loading
function initializeLazyLoading() {
    const images = document.querySelectorAll('img[loading="lazy"]');
    
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.remove('lazy');
                    imageObserver.unobserve(img);
                }
            });
        });
        
        images.forEach(img => {
            imageObserver.observe(img);
        });
    }
}

// Search Functionality
function initializeSearch() {
    const searchInput = document.getElementById('searchInput');
    
    if (searchInput) {
        searchInput.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase();
            searchGalleryItems(searchTerm);
        });
    }
}

function searchGalleryItems(searchTerm) {
    const galleryItems = document.querySelectorAll('.gallery-item');
    
    galleryItems.forEach(item => {
        const title = item.querySelector('h4').textContent.toLowerCase();
        const description = item.querySelector('p') ? item.querySelector('p').textContent.toLowerCase() : '';
        
        if (title.includes(searchTerm) || description.includes(searchTerm)) {
            item.style.display = 'block';
            item.style.animation = 'fadeIn 0.5s ease-in-out';
        } else {
            item.style.display = 'none';
        }
    });
    
    showEmptyMessage();
}

// Keyboard Navigation
function initializeKeyboardNavigation() {
    document.addEventListener('keydown', function(e) {
        const lightboxModal = document.getElementById('lightboxModal');
        
        if (lightboxModal && lightboxModal.style.display === 'block') {
            switch(e.key) {
                case 'ArrowLeft':
                    navigateLightbox('prev');
                    break;
                case 'ArrowRight':
                    navigateLightbox('next');
                    break;
            }
        }
    });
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

// Initialize all functionality
document.addEventListener('DOMContentLoaded', function() {
    initializeGallery();
    initializeLazyLoading();
    initializeSearch();
    initializeKeyboardNavigation();
});

// Add CSS animations
const style = document.createElement('style');
style.textContent = `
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
    
    .gallery-item {
        transition: all 0.3s ease;
    }
    
    .gallery-grid {
        transition: opacity 0.3s ease;
    }
`;
document.head.appendChild(style); 