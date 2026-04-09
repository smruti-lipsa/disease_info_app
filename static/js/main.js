document.addEventListener('DOMContentLoaded', () => {
    const form = document.querySelector('form');
    const button = document.querySelector('button');

    if (form) {
        form.addEventListener('submit', () => {
            button.innerText = "Searching...";
            button.style.opacity = "0.7";
        });
    }
});