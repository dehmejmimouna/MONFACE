from django import forms


class LoginForm(forms.Form):
    email = forms.EmailField(label="Email")
    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput
    )


class InscriptionForm(forms.Form):
    TYPES = [
        ('Etudiant', 'Étudiant'),
        ('Employe', 'Employé')
    ]

    type_compte = forms.ChoiceField(
        choices=TYPES,
        label="Type de compte"
    )

    username = forms.CharField(max_length=150, label="Nom")
    email = forms.EmailField(label="Email")
    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput
    )

    cne = forms.CharField(
        max_length=10, required=False, label="CNE"
    )
    filiere = forms.CharField(
        max_length=50, required=False, label="Filière"
    )

    somme = forms.CharField(
        max_length=50, required=False, label="Matricule"
    )
    departement = forms.CharField(
        max_length=50, required=False, label="Département"
    )

    def clean(self):
        cleaned = super().clean()

        type_compte = cleaned.get('type_compte')

        if type_compte == 'Etudiant':
            if not cleaned.get('cne'):
                self.add_error('cne', 'Le CNE est obligatoire.')
            if not cleaned.get('filiere'):
                self.add_error('filiere', 'La filière est obligatoire.')

        elif type_compte == 'Employe':
            if not cleaned.get('somme'):
                self.add_error('somme', 'Le matricule est obligatoire.')
            if not cleaned.get('departement'):
                self.add_error('departement', 'Le département est obligatoire.')

        return cleaned


class PublicationForm(forms.Form):
    contenu = forms.CharField(
        label="Votre publication",
        widget=forms.Textarea(attrs={
            'rows': 4,
            'placeholder': 'Quoi de neuf ?'
        })
    )