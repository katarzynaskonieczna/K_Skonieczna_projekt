# Views dla projektu VAT - wyświetlanie formularza i generowanie PDF

from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.http import require_http_methods

from .forms import VATSurveyForm
from .pdf_generator import generate_survey_pdf


def index(request):
    """Strona główna - bezpośrednio wyświetla formularz"""
    return survey_form(request)


@require_http_methods(["GET", "POST"])
def survey_form(request):
    if request.method == 'POST':
        form = VATSurveyForm(request.POST)
        
        if form.is_valid():
            # tytuł projektu do nazwy pliku PDF
            project_title = form.cleaned_data.get('tytul_projektu', '').strip() or 'ankieta'

            # Generowanie PDF
            pdf_buffer = generate_survey_pdf(form.cleaned_data, draft_id=None, host=request.get_host())
            
            # Przygotowanie PDF do pobrania
            response = HttpResponse(pdf_buffer, content_type='application/pdf')
            safe_name = project_title.replace(' ', '_')
            response['Content-Disposition'] = f'attachment; filename="ankieta_vat_{safe_name}.pdf"'
            
            return response
    else:
        form = VATSurveyForm()
    
    context = {
        'form': form,
        'page_type': 'form'
    }
    
    return render(request, 'base.html', context)


@require_http_methods(["GET"])
def success_page(request):
    context = {
        'page_type': 'success'
    }
    return render(request, 'base.html', context)
