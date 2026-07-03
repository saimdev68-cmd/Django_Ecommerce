document.querySelectorAll('.dropdown-wrapper').forEach(dropdown => {
    dropdown.addEventListener('click', function(e) {
        if(window.innerWidth <= 1024) {
            const menu = this.querySelector('.dropdown-menu');
            const isVisible = window.getComputedStyle(menu).display === 'block';
            
            // Close other open panels
            document.querySelectorAll('.dropdown-menu').forEach(m => m.style.display = 'none');
            
            if(!isVisible) {
                menu.style.display = 'block';
                e.preventDefault();
            }
        }
    });
});

function toggleMobileMenu() {
    const mobileNav = document.getElementById('mobile-navigation');
    mobileNav.classList.toggle('active');
}

// Close the drawer automatically if you click outside the panel boundaries 
document.addEventListener('click', function(event) {
    const mobileNav = document.getElementById('mobile-navigation');
    const toggleBtn = document.querySelector('.mobile-menu-toggle');
    
    if (mobileNav.classList.contains('active') && 
        !mobileNav.contains(event.target) && 
        !toggleBtn.contains(event.target)) {
        mobileNav.classList.remove('active');
    }
});

// Manual cross button dismissal
function dismissToast(button) {
    const toast = button.closest('.toast-card');
    removeToastElement(toast);
}

// Global automated routine handler
function removeToastElement(toast) {
    if (!toast) return;
    
    // Smooth opacity fading transition trigger
    toast.classList.add('toast-fade-out');
    
    // Wipe element container completely out of DOM once execution finishes
    toast.addEventListener('transitionend', function() {
        toast.remove();
        
        // Wipe container entirely if empty to prevent overlay viewport blocks
        const container = document.getElementById('toast-container');
        if (container && container.children.length === 0) {
            container.remove();
        }
    });
}

// Automatically trigger 10-second life limits on load
document.addEventListener('DOMContentLoaded', function() {
    const toasts = document.querySelectorAll('.toast-card');
    
    toasts.forEach((toast) => {
        setTimeout(() => {
            removeToastElement(toast);
        }, 10000); // 10000 milliseconds = 10 seconds
    });
});