from django import forms
from monface_app.models import User, Etudiant, Publication


class LoginForm(forms.Form):
    email = forms.EmailField(label='Email')
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput
    )


class InscriptionEtudiantForm(forms.ModelForm):
    class Meta:
        model = Etudiant
        fields = ['username', 'password', 'email', 'cne', 'filiere']


class PublicationForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = ['contenu']
        widgets = {
            'contenu': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Écrire une publication...'
            })
        }