# Formularz Django dla ankiety VAT - tworzenie pól formularza 

from django import forms

YES_NO_CHOICES = [
    ('', '-- Wybierz --'),
    ('tak', 'TAK'),
    ('nie', 'NIE')
]

PRAWO_ODLICZENIA_CHOICES = [
    ('', '-- Wybierz opcję --'),
    ('bez_odliczenia', 'Bez odliczenia'),
    ('odliczenie_100', 'Odliczenie w 100 %'),
    ('odliczenie_prewsp', 'Odliczenie prewspółczynnikiem'),
    ('odliczenie_prewsp_proporcja', 'Odliczenie prewspółczynnikiem i proporcją'),
    ('odliczenie_proporcja', 'Odliczenie proporcją'),
    ('odliczenie_czesciowe', 'Odliczenie częściowe (od wybranych zakupów)')
]


class VATSurveyForm(forms.Form):
    
    # SEKCJA A: INFORMACJE O PROJEKCIE
    tytul_projektu = forms.CharField(
        max_length=500,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )
    
    nazwa_programu = forms.CharField(
        max_length=500,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )
    
    nazwa_instytucji = forms.CharField(
        max_length=500,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )
    
    zrodla_finansowania = forms.CharField(
        max_length=500,
        required=True,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3
        })
    )
    
    jednostka_realizujaca = forms.CharField(
        max_length=500,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )
    
    # SEKCJA B: KIEROWNIK PROJEKTU
    kierownik_tytul_imie_nazwisko = forms.CharField(
        max_length=500,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )
    
    kierownik_tel = forms.CharField(
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )
    
    kierownik_email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control'
        })
    )
    
    # SEKCJA C: OSOBA DO KONTAKTU
    kontakt_tytul_imie_nazwisko = forms.CharField(
        max_length=500,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )
    
    kontakt_tel = forms.CharField(
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )
    
    kontakt_email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control'
        })
    )
    
    kontakt_rola = forms.CharField(
        max_length=500,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )
    
    # SEKCJA D: PYTANIA VAT - Pytanie I
    q1 = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    # Pytanie II - Warunki zewnętrzne
    q2_1 = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q2_2 = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q2_3 = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    # Pytanie III
    q3 = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    # Pytanie IV - Charakter projektu
    q4_badawczy = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q4_dydaktyczny = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q4_komercyjny = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q4_inwestycyjny = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q4_uwagi = forms.CharField(
        max_length=2000,
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 2
        })
    )
    
    # Pytanie V
    q5 = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    # Pytanie VI - Planowane działalności
    q6_1 = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q6_2a = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q6_2b = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q6_3a = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q6_3b = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q6_3c = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q6_3d = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q6_4 = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q6_5 = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    q6_6 = forms.ChoiceField(
        required=False,
        choices=YES_NO_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    # SEKCJA E: DODATKI
    projekt_komercyjny = forms.ChoiceField(
        required=False,
        choices=[('', '-- Brak potencjału --'), ('tak', 'TAK'), ('nie', 'NIE')],
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )

    opis_potencjalu_komercyjnego = forms.CharField(
        max_length=2000,
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3
        })
    )

    prawo_odliczenia_vat = forms.ChoiceField(
        required=False,
        choices=PRAWO_ODLICZENIA_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )

    zalaczniki = forms.CharField(
        max_length=2000,
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4
        })
    )
    
    uwagi_koncowe = forms.CharField(
        max_length=2000,
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3
        })
    )
