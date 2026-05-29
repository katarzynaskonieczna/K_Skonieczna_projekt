# Generator PDF dla ankiety VAT - wykorzystuje ReportLab do tworzenia PDF z polskimi znakami 

from io import BytesIO
from datetime import datetime
from reportlab.lib.pagesizes import A4, landscape
# from reportlab.lib.pagesizes import A4, portrait - zastanowić się czy nie lepiej A4 w pionie? chociaż niektore tabele z sekcji A, B i C są szerokie....
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Arial na poziomie modułu - o ile się da
try:
    pdfmetrics.registerFont(TTFont('Arial', 'C:/Windows/Fonts/arial.ttf'))
    pdfmetrics.registerFont(TTFont('Arial-Bold', 'C:/Windows/Fonts/arialbd.ttf'))
    ARIAL_AVAILABLE = True
except:
    ARIAL_AVAILABLE = False

# Rejestracja DejaVu jako fallback dla Arial - poobno DejaVu jest dostępne w ReportLab i ma szerokie wsparcie dla polskich znaków i jest darmowa, ale może nie być dostępna w systemie
try:
    pdfmetrics.registerFont(TTFont('DejaVuSans', 'DejaVuSans.ttf'))
    pdfmetrics.registerFont(TTFont('DejaVuSans-Bold', 'DejaVuSans-Bold.ttf'))
    DEJAVU_AVAILABLE = True
except:
    DEJAVU_AVAILABLE = False


def generate_survey_pdf(form_data, draft_id=None, host='127.0.0.1:8000'):
    # Generuje PDF z danymi z formularza ankiety VAT
    # Args: form_data (dict): Dane z formularza HTML i dalej Returns: BytesIO: czyli PDF w formacie binarnym (do pobrania)
    
    # Tworzenie bufora PDF
    pdf_buffer = BytesIO()
    
    # Wybór czcionki - priorytet: Arial > DejaVu > Helvetica
    if ARIAL_AVAILABLE:
        font_normal = 'Arial'
        font_bold = 'Arial-Bold'
    elif DEJAVU_AVAILABLE:
        font_normal = 'DejaVuSans'
        font_bold = 'DejaVuSans-Bold'
    else:
        # Fallback do Helvetica z kodowaniem UTF-8
        font_normal = 'Helvetica'
        font_bold = 'Helvetica-Bold'
    
    # Ustawienia dokumentu w formacie A4 poziomo (zastanowić siś czy nie zmienić na pionowy!)
    doc = SimpleDocTemplate(
        pdf_buffer,
        pagesize=landscape(A4),
        rightMargin=0.5*cm,
        leftMargin=0.5*cm,
        topMargin=0.5*cm,
        bottomMargin=0.5*cm,
        encoding='utf-8'
    )
    
    # Style
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        fontName=font_bold,
        textColor=colors.HexColor('#0066cc'),
        spaceAfter=12,
        alignment=TA_CENTER,
        encoding='utf-8'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=12,
        fontName=font_bold,
        textColor=colors.HexColor('#0066cc'),
        spaceAfter=8,
        spaceBefore=8,
        encoding='utf-8'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=10,
        fontName=font_normal,
        encoding='utf-8'
    )

    # Style dla pytań i komórek tabeli 
    question_style = ParagraphStyle(
        'QuestionStyle',
        parent=normal_style,
        fontSize=8,
        fontName=font_normal,
        alignment=TA_LEFT,
    )

    center_cell_style = ParagraphStyle(
        'CenterCell',
        parent=normal_style,
        fontSize=8,
        fontName=font_normal,
        alignment=TA_CENTER,
    )
    
    def mark(value):
        return '☑' if value == 'tak' else '☐'

    def mark_yes(value):
        return 'TAK' if value == 'tak' else ''

    def mark_no(value):
        return 'NIE' if value == 'nie' else ''

    def text_or_empty(value):
        return value if value else ''
    
    # Elementy dokumentu
    elements = []
    
    # Nagłówek główny
    title = Paragraph("Ankieta VAT - Informacje o projekcie w zakresie podatku VAT", title_style)
    elements.append(title)
    elements.append(Spacer(1, 0.3*cm))
    
    # CZĘŚĆ 1: Informacje o projekcie
    elements.append(Paragraph("A. Informacje o projekcie", heading_style))
    
    # Tabela 1 - Dane projektowe
    project_data = [
        ['LP.', 'DANE', 'WARTOŚĆ'],
        ['1.', 'TYTUŁ PROJEKTU', form_data.get('tytul_projektu', '')],
        ['2.', 'NAZWA PROGRAMU', form_data.get('nazwa_programu', '')],
        ['3.', 'NAZWA INSTYTUCJI FINANSUJĄCEJ', form_data.get('nazwa_instytucji', '')],
        ['4.', 'ŹRÓDŁA FINANSOWANIA (szczegółowy opis)', form_data.get('zrodla_finansowania', '')],
        ['5.', 'JEDNOSTKA REALIZUJĄCA PROJEKT', form_data.get('jednostka_realizujaca', '')],
    ]
    # Zawijanie tekstu i automatyczne dopasowanie wysokości wierszy
    for i in range(1, len(project_data)):
        try:
            project_data[i][1] = Paragraph(project_data[i][1], question_style)
        except Exception:
            project_data[i][1] = Paragraph(str(project_data[i][1]), question_style)
        try:
            project_data[i][2] = Paragraph(project_data[i][2] or '', normal_style)
        except Exception:
            project_data[i][2] = Paragraph(str(project_data[i][2]), normal_style)

    table1 = Table(project_data, colWidths=[1*cm, 5*cm, 11*cm])
    table1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#0000cc")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('FONTNAME', (0, 0), (-1, 0), font_bold),
        ('FONTNAME', (0, 1), (-1, -1), font_normal),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
    ]))
    elements.append(table1)
    elements.append(Spacer(1, 0.3*cm))
    
    # Kierownik projektu
    elements.append(Paragraph("B. Kierownik Projektu", heading_style))
    manager_data = [
        ['POLE', 'WARTOŚĆ'],
        ['Tytuł, imię i nazwisko', form_data.get('kierownik_tytul_imie_nazwisko', '')],
        ['Telefon', form_data.get('kierownik_tel', '')],
        ['E-mail', form_data.get('kierownik_email', '')],
    ]
    
    table_manager = Table(manager_data, colWidths=[5*cm, 12*cm])
    table_manager.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0066cc')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), font_bold),
        ('FONTNAME', (0, 1), (-1, -1), font_normal),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
    ]))
    elements.append(table_manager)
    elements.append(Spacer(1, 0.3*cm))
    
    # Osoba do kontaktu
    elements.append(Paragraph("C. Osoba do Kontaktu", heading_style))
    contact_data = [
        ['POLE', 'WARTOŚĆ'],
        ['Tytuł, imię i nazwisko', form_data.get('kontakt_tytul_imie_nazwisko', '')],
        ['Telefon', form_data.get('kontakt_tel', '')],
        ['E-mail', form_data.get('kontakt_email', '')],
        ['Rola w projekcie', form_data.get('kontakt_rola', '')],
    ]
    
    table_contact = Table(contact_data, colWidths=[5*cm, 12*cm])
    table_contact.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0066cc')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), font_bold),
        ('FONTNAME', (0, 1), (-1, -1), font_normal),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
    ]))
    elements.append(table_contact)
    elements.append(Spacer(1, 0.3*cm))
    
    # CZĘŚĆ 2: Pytania VAT
    elements.append(PageBreak())
    elements.append(Paragraph("D. Pytania dotyczące ustalenia prawa do odliczenia podatku VAT w projekcie", heading_style))
    elements.append(Paragraph("Opracowanie na podstawie wniosku o dofinansowanie", ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=10,
        fontName='Helvetica-Oblique'
    )))
    elements.append(Spacer(1, 0.2*cm))

    # Definicje i załączniki
    elements.append(Paragraph("Dodatkowe definicje projektu i wymagane załączniki:", heading_style))
    definitions_text = (
        "1. projekt inwestycyjny – projekt, w którym nakłady są przeznaczone tylko i wyłącznie na zakup lub wytworzenie środka trwałego.<br/><br/>"
        "2. badania podstawowe – zgodnie z definicją ustawy - Prawo o szkolnictwie Wyższym i Nauce: prace empiryczne lub teoretyczne mające przede wszystkim na celu zdobywanie nowej wiedzy o podstawach zjawisk i obserwowalnych faktów, bez nastawienia na bezpośrednie zastosowanie komercyjne.<br/><br/>"
        "3. studia nieodpłatne - studia stacjonarne pierwszego i drugiego stopnia, stacjonarne jednolite studia magisterskie, studia doktoranckie, nieodpłatne studia podyplomowe, wraz z przygotowaniem prac dyplomowych.<br/><br/>"
        "4. studia odpłatne - odpłatne studia niestacjonarne pierwszego i drugiego stopnia, odpłatne jednolite studia magisterskie, odpłatne studia podyplomowe, wraz z przygotowaniem prac dyplomowych."
    )
    elements.append(Paragraph(definitions_text, normal_style))
    elements.append(Spacer(1, 0.2*cm))

    # Załączniki - przedstawienie jako tabela z kolumnami TAK / NIE 
    zalaczniki_raw = text_or_empty(form_data.get('zalaczniki'))
    attachments_items = [
        ('Robocza wersja wniosku o dofinansowanie projektu', 'robocza' in zalaczniki_raw.lower()),
        ('Projekt ma potencjał komercyjny', form_data.get('projekt_komercyjny') == 'tak'),
        ('Opis potencjału komercyjnego (czy uzupełniono)', bool(text_or_empty(form_data.get('opis_potencjalu_komercyjnego')))),
        ('Kopie umów / projekty umów (konsorcjum, współpraca)', 'umow' in zalaczniki_raw.lower()),
        ('Kopia umowy sprzedaży', 'sprzeda' in zalaczniki_raw.lower()),
    ]

    elements.append(Paragraph("D. Dodatkowe definicje projektu i wymagane załączniki:", heading_style))
    att_table_data = [['POZYCJA', 'TAK', 'NIE']]
    for label, present in attachments_items:
        att_table_data.append([label, 'TAK' if present else '', 'NIE' if not present else ''])

    # Zawijanie i dopasowanie wysokości wiersza
    att_table_wrapped = [att_table_data[0]]
    for row in att_table_data[1:]:
        att_table_wrapped.append([
            Paragraph(row[0], question_style),
            Paragraph(row[1] or '', center_cell_style),
            Paragraph(row[2] or '', center_cell_style)
        ])

    att_table = Table(att_table_wrapped, colWidths=[18*cm, 2.5*cm, 2.5*cm])
    # styl dla tabeli załączników
    att_style = [
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0066cc')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('ALIGN', (0, 1), (0, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), font_bold),
        ('FONTNAME', (0, 1), (-1, -1), font_normal),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]

    # kolorowanie TAK/NIE komórek na zielono/czerwono
    for idx, row in enumerate(att_table_data[1:], start=1):
        if row[1] == 'TAK':
            att_style.append(('BACKGROUND', (1, idx), (1, idx), colors.HexColor('#ccffcc')))
            att_style.append(('TEXTCOLOR', (1, idx), (1, idx), colors.HexColor("#006600")))
            att_style.append(('FONTNAME', (1, idx), (1, idx), font_bold))
        if row[2] == 'NIE':
            att_style.append(('BACKGROUND', (2, idx), (2, idx), colors.HexColor('#ffcccc')))
            att_style.append(('TEXTCOLOR', (2, idx), (2, idx), colors.HexColor("#660000")))
            att_style.append(('FONTNAME', (2, idx), (2, idx), font_bold))

    att_table.setStyle(TableStyle(att_style))
    elements.append(att_table)
    elements.append(Spacer(1, 0.4*cm))

    # Prawo do odliczenia
    elements.append(Paragraph("Prawo do odliczenia podatku VAT w projekcie:", heading_style))
    vat_deduction = text_or_empty(form_data.get('prawo_odliczenia_vat'))
    vat_mapping = {
        'bez_odliczenia': 'Bez odliczenia',
        'odliczenie_100': 'Odliczenie w 100 %',
        'odliczenie_prewsp': 'Odliczenie prewspółczynnikiem',
        'odliczenie_prewsp_proporcja': 'Odliczenie prewspółczynnikiem i proporcją',
        'odliczenie_proporcja': 'Odliczenie proporcją',
        'odliczenie_czesciowe': 'Odliczenie częściowe (od wybranych zakupów)'
    }
    elements.append(Paragraph(vat_mapping.get(vat_deduction, vat_deduction or 'Brak danych'), normal_style))
    elements.append(Spacer(1, 0.3*cm))

    elements.append(Paragraph("A. Czy projekt ma potencjał komercyjny?", heading_style))
    elements.append(Paragraph(text_or_empty(form_data.get('projekt_komercyjny')), normal_style))
    elements.append(Spacer(1, 0.2*cm))

    elements.append(Paragraph("B. Opis potencjału komercyjnego projektu:", heading_style))
    elements.append(Paragraph(text_or_empty(form_data.get('opis_potencjalu_komercyjnego')), normal_style))
    elements.append(Spacer(1, 0.3*cm))

    elements.append(Paragraph("C. Lista załączników zgłoszona przez projektodawcę:", heading_style))
    elements.append(Paragraph(text_or_empty(form_data.get('zalaczniki')), normal_style))
    elements.append(Spacer(1, 0.3*cm))

    elements.append(Paragraph("D. Pytania dotyczące ustalenia prawa do odliczenia podatku VAT w projekcie", heading_style))
    elements.append(Paragraph("Opracowanie na podstawie wniosku o dofinansowanie", ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=10,
        fontName='Helvetica-Oblique'
    )))
    elements.append(Spacer(1, 0.2*cm))
    
    questions_data = [
        ['PYTANIE', 'TAK', 'NIE'],
        [
            'I. Czy zgodnie z wytycznymi dot. kwalifikowalności kosztów w programie, podatek VAT może stanowić koszt kwalifikowalny w projekcie?',
            mark_yes(form_data.get('q1')),
            mark_no(form_data.get('q1'))
        ],
        [
            'II.1. Warunek istnienia potencjału komercyjnego w projekcie (czy występuje potencjał komercyjny)?',
            mark_yes(form_data.get('q2_1')),
            mark_no(form_data.get('q2_1'))
        ],
        [
            'II.2. Zakaz gospodarczego wykorzystania majątku trwałego (czy obowiązuje zakaz gospodarczego wykorzystania)?',
            mark_yes(form_data.get('q2_2')),
            mark_no(form_data.get('q2_2'))
        ],
        [
            'II.3. Zakaz wykorzystania majątku do celów dydaktycznych (czy obowiązuje zakaz dydaktyczny)?',
            mark_yes(form_data.get('q2_3')),
            mark_no(form_data.get('q2_3'))
        ],

        [
            'III. Czy projekt będzie realizowany w ramach konsorcjum/ innej umowy?',
            mark_yes(form_data.get('q3')),
            mark_no(form_data.get('q3'))
        ],
        [
            'IV.1. Badawczy — czy projekt ma charakter badawczy?',
            mark_yes(form_data.get('q4_badawczy')),
            mark_no(form_data.get('q4_badawczy'))
        ],
        [
            'IV.2. Dydaktyczny — czy projekt ma charakter dydaktyczny?',
            mark_yes(form_data.get('q4_dydaktyczny')),
            mark_no(form_data.get('q4_dydaktyczny'))
        ],
        [
            'IV.3. Komercyjny — czy projekt ma charakter komercyjny?',
            mark_yes(form_data.get('q4_komercyjny')),
            mark_no(form_data.get('q4_komercyjny'))
        ],
        [
            'IV.4. Inwestycyjny — czy projekt ma charakter inwestycyjny?',
            mark_yes(form_data.get('q4_inwestycyjny')),
            mark_no(form_data.get('q4_inwestycyjny'))
        ],
        [
            'V. Czy następuje przeniesienie praw własności do rezultatów/wyników projektu?',
            mark_yes(form_data.get('q5')),
            mark_no(form_data.get('q5'))
        ],
        [
            'VI.1. Przeprowadzenie badań podstawowych — czy planowane?',
            mark_yes(form_data.get('q6_1')),
            mark_no(form_data.get('q6_1'))
        ],
        [
            'VI.2a. Zastosowanie do prowadzenia studiów — nieodpłatnych',
            mark_yes(form_data.get('q6_2a')),
            mark_no(form_data.get('q6_2a'))
        ],
        [
            'VI.2b. Zastosowanie do prowadzenia studiów — odpłatnych',
            mark_yes(form_data.get('q6_2b')),
            mark_no(form_data.get('q6_2b'))
        ],
        [
            'VI.3a. Zastosowanie majątku — studia nieodpłatne',
            mark_yes(form_data.get('q6_3a')),
            mark_no(form_data.get('q6_3a'))
        ],
        [
            'VI.3b. Zastosowanie majątku — studia odpłatne',
            mark_yes(form_data.get('q6_3b')),
            mark_no(form_data.get('q6_3b'))
        ],
        [
            'VI.3c. Zastosowanie majątku — badań naukowych',
            mark_yes(form_data.get('q6_3c')),
            mark_no(form_data.get('q6_3c'))
        ],
        [
            'VI.3d. Zastosowanie majątku — działalności komercyjnej',
            mark_yes(form_data.get('q6_3d')),
            mark_no(form_data.get('q6_3d'))
        ],
        [
            'VI.4. Publikowanie rezultatów w Open Access — czy planowane?',
            mark_yes(form_data.get('q6_4')),
            mark_no(form_data.get('q6_4'))
        ],
        [
            'VI.5. Udostępnienie w ramach konferencji UMK — czy planowane?',
            mark_yes(form_data.get('q6_5')),
            mark_no(form_data.get('q6_5'))
        ],
        [
            'VI.6. Zastosowanie do usług zwolnionych z VAT — czy planowane?',
            mark_yes(form_data.get('q6_6')),
            mark_no(form_data.get('q6_6'))
        ],
    ]
    
    answer_flags = []
    for row in questions_data[1:]:
        # do przechowania stringów (mogą być nawet puste)
        answer_flags.append((row[1], row[2]))

    # zawijanie tekstu i automatyczne dopasowanie wysokości wiersza
    for r_idx, row in enumerate(questions_data):
        if r_idx == 0:
            continue
        try:
            row[0] = Paragraph(row[0], question_style)
        except Exception:
            row[0] = Paragraph(str(row[0]), question_style)
        orig_yes, orig_no = answer_flags[r_idx-1]
        row[1] = Paragraph(orig_yes or '', center_cell_style)
        row[2] = Paragraph(orig_no or '', center_cell_style)

    table_questions = Table(questions_data, colWidths=[11*cm, 2.5*cm, 2.5*cm])
    # podstawowy styl tabeli
    q_style = [
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0066cc')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('ALIGN', (0, 1), (0, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), font_bold),
        ('FONTNAME', (0, 1), (-1, -1), font_normal),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]

    # podświetlenie zielone dla komórek z 'TAK' i czerwone dla 'NIE' 
    for idx, (orig_yes, orig_no) in enumerate(answer_flags, start=1):
        try:
            if orig_yes == 'TAK':
                q_style.append(('BACKGROUND', (1, idx), (1, idx), colors.HexColor('#ccffcc')))
                q_style.append(('TEXTCOLOR', (1, idx), (1, idx), colors.HexColor('#006600')))
                q_style.append(('FONTNAME', (1, idx), (1, idx), font_bold))
            if orig_no == 'NIE':
                q_style.append(('BACKGROUND', (2, idx), (2, idx), colors.HexColor('#ffcccc')))
                q_style.append(('TEXTCOLOR', (2, idx), (2, idx), colors.HexColor('#660000')))
                q_style.append(('FONTNAME', (2, idx), (2, idx), font_bold))
        except Exception:
            pass

    table_questions.setStyle(TableStyle(q_style))
    elements.append(table_questions)
    elements.append(Spacer(1, 0.3*cm))
    
    # Data, podpis 
    elements.append(Spacer(1, 1.8*cm))
    elements.append(Paragraph(f"Data wygenerowania: {datetime.now().strftime('%d.%m.%Y %H:%M')}", normal_style))
    elements.append(Spacer(1, 0.8*cm))

    # Linia dla podpisu 
    signature_data = [
        ['……………………………………………………….', '', '……………………………………………………….'],
        ['(data, czytelny podpis kierownika projektu)', '', '(data, podpis Kwestora / Zastepcy Kwestora CM UMK)'],
    ]

    # Odstęp między wielokropkiem a opisem podpisu (oba podpisy)
    table_signature = Table(signature_data, colWidths=[6*cm, 2*cm, 6*cm], rowHeights=[0.9*cm, 0.45*cm])
    table_signature.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('ALIGN', (0, 1), (-1, 1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
    ]))
    elements.append(table_signature)
    
    # Budowanie dokumentu
    doc.build(elements)
    
    # Powrót do początku bufora
    pdf_buffer.seek(0)
    
    return pdf_buffer
