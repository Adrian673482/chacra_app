// Validación básica de formularios
document.addEventListener('DOMContentLoaded', () => {
    const forms = document.querySelectorAll('form.needs-validation');

    forms.forEach(form => {
        form.addEventListener('submit', event => {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
                alert('Por favor, completá todos los campos obligatorios.');
            }
            form.classList.add('was-validated');
        });
    });
});

// Confirmación antes de eliminar (si agregás botones de eliminar)
function confirmarEliminacion(nombre) {
    return confirm(`¿Estás seguro de que querés eliminar "${nombre}"? Esta acción no se puede deshacer.`);
}

// Scroll suave para enlaces internos
document.querySelectorAll('a[href^="#"]').forEach(enlace => {
    enlace.addEventListener('click', function(e) {
        e.preventDefault();
        const destino = document.querySelector(this.getAttribute('href'));
        if (destino) {
            destino.scrollIntoView({ behavior: 'smooth' });
        }
    });
});

document.addEventListener('DOMContentLoaded', () => {
    const form = document.querySelector('form.needs-validation');
    form.addEventListener('submit', event => {
        if (!form.checkValidity()) {
            event.preventDefault();
            event.stopPropagation();
            alert('Por favor, completá todos los campos obligatorios.');
        }
        form.classList.add('was-validated');
    });

    // Tu lógica de variedades y meses...
});

document.addEventListener("DOMContentLoaded", function () {
    const main = document.querySelector("main");
    main.style.opacity = 0;
    setTimeout(() => {
        main.style.transition = "opacity 0.8s ease-in-out";
        main.style.opacity = 1;
    }, 100);
});
