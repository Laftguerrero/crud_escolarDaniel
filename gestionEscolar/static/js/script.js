// Header que cambia al hacer scroll
const header = document.querySelector('header');
window.addEventListener('scroll', () => header.classList.toggle('sticky', window.scrollY > 60));

const hero = document.querySelector('.hero');
const baseImg = hero?.dataset.staticImg || '/static/img/';
const imagenes = [
    `${baseImg}imagen.jpg`,
    `${baseImg}esc.jpg`,
    `${baseImg}libro.jpg`,
    `${baseImg}img3.jpg`
];
let indice = 0;
function cambiarImagen() {
    if (!hero) return;
    hero.style.backgroundImage = `linear-gradient(to right, rgba(70,0,0,.85), rgba(0,0,0,.6)), url("${imagenes[indice]}")`;
    indice = (indice + 1) % imagenes.length;
}
cambiarImagen();
setInterval(cambiarImagen, 5000);

const menuIcon = document.querySelector('#menu-icon');
const menu = document.querySelector('.menu');
menuIcon.onclick = () => { menu.classList.toggle('open'); menuIcon.classList.toggle('bx-x'); };
document.querySelectorAll('.menu a').forEach(a => a.onclick = () => { menu.classList.remove('open'); menuIcon.classList.remove('bx-x'); });

// Efectos de librerías externas (la página funciona aunque no carguen)
if (typeof Typed !== 'undefined') {
    new Typed('#typed', {
        strings: ['Tu éxito académico empieza aquí', 'Ordena tus materias, tareas y proyectos', 'Controla tus calificaciones sin estrés'],
        typeSpeed: 50, backSpeed: 30, loop: true, cursorChar: ''
    });
}
if (typeof Swiper !== 'undefined') {
    new Swiper('.swiper', { loop: true, pagination: { el: '.swiper-pagination' },
        navigation: { nextEl: '.swiper-button-next', prevEl: '.swiper-button-prev' } });
}
if (typeof AOS !== 'undefined') AOS.init();

// Filtro de anuncios
const filtros = document.querySelectorAll('.filtro');
filtros.forEach(btn => btn.addEventListener('click', () => {
    filtros.forEach(b => b.classList.remove('activo'));
    btn.classList.add('activo');
    document.querySelectorAll('.anuncio').forEach(a => {
        a.style.display = (btn.dataset.filtro === 'todos' || a.dataset.tipo === btn.dataset.filtro) ? '' : 'none';
    });
}));

// Formulario de contacto
const formContacto = document.getElementById('form-contacto');
const estadoContacto = document.getElementById('contacto-estado');
formContacto.addEventListener('submit', e => {
    e.preventDefault();
    let valido = true;
    formContacto.querySelectorAll('input, select, textarea').forEach(c => {
        const ok = c.checkValidity() && c.value.trim() !== '';
        c.classList.toggle('invalido', !ok);
        if (!ok) valido = false;
    });
    if (!valido) { estadoContacto.style.color = '#ffd3d3'; estadoContacto.textContent = 'Revisa los campos marcados en rojo.'; return; }
    estadoContacto.style.color = '#c9ffd3';
    estadoContacto.textContent = `¡Gracias, ${formContacto.nombre.value.trim()}! Tu mensaje fue enviado.`;
    formContacto.reset();
});
