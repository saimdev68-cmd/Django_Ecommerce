let currentSlideIndex = 0;
const slides = document.querySelectorAll('#hero-slider .slide');
const dots = document.querySelectorAll('.slider-dots .dot');

function updateSliderView() {
    slides.forEach((slide, index) => {
        if (index === currentSlideIndex) {
            slide.classList.add('active');
            dots[index].classList.add('active');
        } else {
            slide.classList.remove('active');
            dots[index].classList.remove('active');
        }
    });
}

function moveSlide(direction) {
    currentSlideIndex += direction;
    if (currentSlideIndex >= slides.length) {
        currentSlideIndex = 0;
    } else if (currentSlideIndex < 0) {
        currentSlideIndex = slides.length - 1;
    }
    updateSliderView();
}

function goToSlide(index) {
    currentSlideIndex = index;
    updateSliderView();
}

// Optional Automation Loop: Cycle images dynamically every 6.5 seconds
let autoCycleTimer = setInterval(() => moveSlide(1), 6500);

// Clear cycle behavior if user interacts directly with control points
document.querySelectorAll('.slider-arrow, .dot').forEach(control => {
    control.addEventListener('click', () => {
        clearInterval(autoCycleTimer);
    });
});