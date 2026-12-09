// Calculadora de calificaciones (adaptada de la calculadora de promedio)
const formCalif = document.getElementById('form-calif');
const tabla = document.getElementById('tabla-calif');
const resultadoEl = document.getElementById('resultado');
const promGeneralEl = document.getElementById('promedio-general');
let materias = [];
try { materias = JSON.parse(localStorage.getItem('materias')) || []; } catch (e) { materias = []; }

function clasificar(p) {
    if (p >= 95) return 'Excelente';
    if (p >= 85) return 'Muy bien';
    if (p >= 70) return 'Bien';
    return 'Reprobado';
}

function dibujarTabla() {
    tabla.innerHTML = '';
    materias.forEach((m, i) => {
        const tr = document.createElement('tr');
        const clase = m.promedio >= 70 ? 'aprobado' : 'reprobado';
        tr.innerHTML = `<td></td><td>${m.promedio.toFixed(2)}</td><td class="${clase}">${clasificar(m.promedio)}</td>
                        <td><button class="borrar" aria-label="Eliminar" data-i="${i}">&times;</button></td>`;
        tr.firstChild.textContent = m.nombre;
        tabla.appendChild(tr);
    });
    if (materias.length) {
        const g = materias.reduce((s, m) => s + m.promedio, 0) / materias.length;
        promGeneralEl.textContent = `Promedio general: ${g.toFixed(2)} (${clasificar(g)})`;
    } else {
        promGeneralEl.textContent = 'Aún no has guardado materias.';
    }
    try { localStorage.setItem('materias', JSON.stringify(materias)); } catch (e) {}
}

formCalif.addEventListener('submit', e => {
    e.preventDefault();
    const nombre = document.getElementById('materia').value.trim();
    const notas = ['c1', 'c2', 'c3'].map(id => document.getElementById(id));
    const valores = notas.map(n => n.value === '' ? NaN : Number(n.value));
    const invalido = !nombre || valores.some(v => isNaN(v) || v < 0 || v > 100);
    document.getElementById('materia').classList.toggle('invalido', !nombre);
    notas.forEach((n, i) => n.classList.toggle('invalido', isNaN(valores[i]) || valores[i] < 0 || valores[i] > 100));
    if (invalido) {
        resultadoEl.style.color = '#ffd3d3';
        resultadoEl.textContent = 'Escribe la materia y calificaciones entre 0 y 100.';
        return;
    }
    const promedio = valores.reduce((a, b) => a + b, 0) / 3;
    materias.push({ nombre, promedio });
    resultadoEl.style.color = promedio >= 70 ? '#c9ffd3' : '#ffd3d3';
    resultadoEl.textContent = `${nombre}: ${promedio.toFixed(2)} — ${clasificar(promedio)}`;
    formCalif.reset();
    dibujarTabla();
});

tabla.addEventListener('click', e => {
    const btn = e.target.closest('.borrar');
    if (!btn) return;
    materias.splice(Number(btn.dataset.i), 1);
    dibujarTabla();
});

dibujarTabla();
