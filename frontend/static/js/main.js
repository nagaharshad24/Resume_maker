document.addEventListener('DOMContentLoaded', () => {
    // Scroll Animation Observer
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // Select all elements with animate-fade-up class
    document.querySelectorAll('.animate-fade-up').forEach(el => {
        // Reset initial state for scroll animation if not already visible
        // (CSS handles the initial keyframe animation, this is for elements further down)
        // We can add a specific class for scroll-triggered animations if needed
        // For now, let's just log that main.js is loaded
    });

    console.log('SKILLSYNC Main JS Loaded');
});
