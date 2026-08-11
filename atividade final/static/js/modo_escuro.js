document.addEventListener('DOMContentLoaded', () => {
    const btn = document.getElementById('btnModoEscuro');
    const body = document.body;

    // Aplica a preferência salva ao carregar a página
    if (localStorage.getItem('modoEscuro') === 'ativado') {
        body.classList.add('modo-escuro');
    }

    if (btn) {
        btn.addEventListener('click', () => {
            body.classList.toggle('modo-escuro');
            const ativado = body.classList.contains('modo-escuro');
            localStorage.setItem('modoEscuro', ativado ? 'ativado' : 'desativado');
        });
    }
});
