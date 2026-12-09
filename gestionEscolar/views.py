import os
import datetime
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .forms import HorarioForm, RegistroForm
from .models import Horario


def index(request):
    return render(request, 'gestionEscolar/index.html')


def horario_list(request):
    query_daniel = request.GET.get("q")
    if query_daniel:
        horarios_daniel = Horario.objects.filter(
            Q(materia__icontains=query_daniel)
            | Q(maestro__icontains=query_daniel)
            | Q(grupo__icontains=query_daniel)
            | Q(horario__icontains=query_daniel)
        ).order_by('materia', 'grupo')
    else:
        horarios_daniel = Horario.objects.all().order_by('materia', 'grupo')
    return render(request, 'gestionEscolar/horario_list.html', {'horarios': horarios_daniel})


@login_required
def crear_horario(request):
    if request.method == 'POST':
        form_daniel = HorarioForm(request.POST)
        if form_daniel.is_valid():
            form_daniel.save()
            return redirect('horario_list')
    else:
        form_daniel = HorarioForm()
    return render(request, 'gestionEscolar/horario_form.html', {'form': form_daniel})


@login_required
def editar_horario(request, pk):
    horario_daniel = get_object_or_404(Horario, pk=pk)
    if request.method == 'POST':
        form_daniel = HorarioForm(request.POST, instance=horario_daniel)
        if form_daniel.is_valid():
            form_daniel.save()
            return redirect('horario_list')
    else:
        form_daniel = HorarioForm(instance=horario_daniel)
    return render(request, 'gestionEscolar/horario_form.html', {'form': form_daniel, 'horario': horario_daniel})


@login_required
def eliminar_horario(request, pk):
    horario_daniel = get_object_or_404(Horario, pk=pk)
    if request.method == 'POST':
        horario_daniel.delete()
        return redirect('horario_list')
    return render(request, 'gestionEscolar/horario_confirm_delete.html', {'horario': horario_daniel})


def generar_pdf_horarios(request):
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
    except ImportError:
        return HttpResponse(
            "Falta instalar la librería reportlab. Ejecuta en tu terminal: pip install reportlab",
            status=500,
            content_type="text/plain; charset=utf-8"
        )

    response_daniel = HttpResponse(content_type='application/pdf')
    response_daniel['Content-Disposition'] = 'inline; filename="horarios_escolares_DANIEL.pdf"'
    pdf_daniel = canvas.Canvas(response_daniel, pagesize=letter)
    pdf_daniel.setTitle("Reporte de Horarios Escolares")

    width, height = letter
    encabezados = ["Materia", "Maestro", "Grupo", "Horario"]
    posiciones_x = [50, 200, 340, 410]
    fecha_generacion_daniel = datetime.date.today().strftime("%d/%m/%Y")
    pagina_actual_daniel = 1

    ruta_imagen_daniel = os.path.join(settings.BASE_DIR, 'gestionEscolar', 'static', 'gestionEscolar', 'IMG2.jpg')
    if os.path.exists(ruta_imagen_daniel):
        pdf_daniel.drawImage(ruta_imagen_daniel, 50, height - 75, width=42, height=42, preserveAspectRatio=True, mask='auto')

    # Título centrado del reporte
    pdf_daniel.setFont("Helvetica-Bold", 16)
    pdf_daniel.drawCentredString(width / 2, height - 55, "Lista de Horarios y Maestros")

    def dibujar_encabezado(y_pos):
        pdf_daniel.setFont("Helvetica-Bold", 12)
        for x, encabezado in zip(posiciones_x, encabezados):
            pdf_daniel.drawString(x, y_pos, encabezado)
        pdf_daniel.line(50, y_pos - 10, width - 50, y_pos - 10)
        return y_pos - 30

    # Pie de página con fecha de generación y numeración de páginas
    def dibujar_pie_pagina(num_pagina):
        pdf_daniel.setFont("Helvetica-Oblique", 10)
        pdf_daniel.drawString(50, 30, f"Fecha de generación: {fecha_generacion_daniel}")
        pdf_daniel.drawRightString(width - 50, 30, f"Página {num_pagina}")

    y = dibujar_encabezado(height - 95)

    query_daniel = request.GET.get("q")
    if query_daniel:
        horarios_daniel = Horario.objects.filter(
            Q(materia__icontains=query_daniel)
            | Q(maestro__icontains=query_daniel)
            | Q(grupo__icontains=query_daniel)
            | Q(horario__icontains=query_daniel)
        ).order_by('materia', 'grupo')
    else:
        horarios_daniel = Horario.objects.all().order_by('materia', 'grupo')

    pdf_daniel.setFont("Helvetica", 11)
    for item in horarios_daniel:
        if y < 65:
            dibujar_pie_pagina(pagina_actual_daniel)
            pdf_daniel.showPage()
            pagina_actual_daniel += 1
            y = dibujar_encabezado(height - 50)
            pdf_daniel.setFont("Helvetica", 11)

        pdf_daniel.drawString(50, y, item.materia[:26])
        pdf_daniel.drawString(200, y, item.maestro[:26])
        pdf_daniel.drawString(340, y, item.grupo[:12])
        pdf_daniel.drawString(410, y, item.horario[:22])
        y -= 18

    dibujar_pie_pagina(pagina_actual_daniel)
    pdf_daniel.showPage()
    pdf_daniel.save()
    return response_daniel


def register(request):
    if request.user.is_authenticated:
        return redirect('horario_list')

    if request.method == 'POST':
        form_daniel = RegistroForm(request.POST)
        if form_daniel.is_valid():
            form_daniel.save()
            return redirect('login')
    else:
        form_daniel = RegistroForm()
    return render(request, 'registration/register.html', {'form': form_daniel})
