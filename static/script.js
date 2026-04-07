console.log("Contacts Manager prêt !");

// Animation lors de l'ajout d'un nouveau contact
document.querySelectorAll("form").forEach(form => {
    form.addEventListener("submit", () => {
        const contacts = document.querySelectorAll(".contact-list li");
        contacts.forEach((li, index) => {
            li.style.animationDelay = `${index * 0.1}s`;
            li.classList.add("fade-in");
        });
    });
});