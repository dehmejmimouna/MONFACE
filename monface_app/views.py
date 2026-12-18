from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages

from .models import User, Etudiant, Employe, Publication
from .forms import LoginForm, InscriptionForm, PublicationForm


def get_logged_user(request):
    user_id = request.session.get('logged_user_id')
    if user_id:
        return User.objects.filter(id=user_id).first()
    return None


def home(request):
    utilisateur = get_logged_user(request)

    if not utilisateur:
        return redirect('login')

    publications = Publication.objects.all().order_by('-date_publication')

    amis = utilisateur.amis.all()

    suggestions = User.objects.exclude(
        id=utilisateur.id
    ).exclude(
        id__in=amis.values_list('id', flat=True)
    )

    return render(request, 'monface_app/home.html', {
        'utilisateur': utilisateur,
        'publications': publications,
        'amis': amis,
        'suggestions': suggestions
    })


def register(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            if User.objects.filter(username=data['username']).exists():
                form.add_error('username', 'Ce nom existe déjà.')

            elif User.objects.filter(email=data['email']).exists():
                form.add_error('email', 'Cet email existe déjà.')

            else:
                user = User.objects.create(
                    username=data['username'],
                    email=data['email'],
                    password=make_password(data['password'])
                )

                if data['type_compte'] == 'Etudiant':
                    Etudiant.objects.create(
                        user_ptr=user,
                        cne=data['cne'],
                        filiere=data['filiere']
                    )

                else:
                    Employe.objects.create(
                        user_ptr=user,
                        somme=data['somme'],
                        departement=data['departement']
                    )

                messages.success(request, 'Compte créé avec succès.')
                return redirect('login')

    else:
        form = InscriptionForm()

    return render(request, 'monface_app/register.html', {
        'form': form
    })


def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            utilisateur = User.objects.filter(email=email).first()

            if utilisateur:
                valide = check_password(
                    password, utilisateur.password
                ) or password == utilisateur.password

                if valide:
                    request.session['logged_user_id'] = utilisateur.id
                    request.session['logged_username'] = utilisateur.username
                    return redirect('home')

            form.add_error(None, 'Email ou mot de passe incorrect.')

    else:
        form = LoginForm()

    return render(request, 'monface_app/login.html', {
        'form': form
    })


def logout(request):
    request.session.flush()
    return redirect('login')


def profil(request):
    utilisateur = get_logged_user(request)

    if not utilisateur:
        return redirect('login')

    type_compte = 'Utilisateur'
    details = None

    try:
        details = utilisateur.etudiant
        type_compte = 'Étudiant'
    except Etudiant.DoesNotExist:
        try:
            details = utilisateur.employe
            type_compte = 'Employé'
        except Employe.DoesNotExist:
            pass

    return render(request, 'monface_app/profil.html', {
        'utilisateur': utilisateur,
        'details': details,
        'type_compte': type_compte
    })


def modifier_profil(request):
    utilisateur = get_logged_user(request)

    if not utilisateur:
        return redirect('login')

    try:
        details = utilisateur.etudiant
        type_compte = 'Etudiant'
    except Etudiant.DoesNotExist:
        try:
            details = utilisateur.employe
            type_compte = 'Employe'
        except Employe.DoesNotExist:
            details = None
            type_compte = ''

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()

        if not username or not email:
            messages.error(request, 'Remplissez tous les champs.')
        elif User.objects.filter(username=username).exclude(id=utilisateur.id).exists():
            messages.error(request, 'Ce nom est déjà utilisé.')
        elif User.objects.filter(email=email).exclude(id=utilisateur.id).exists():
            messages.error(request, 'Cet email est déjà utilisé.')
        else:
            utilisateur.username = username
            utilisateur.email = email
            utilisateur.save()

            if type_compte == 'Etudiant':
                details.cne = request.POST.get('cne', '')
                details.filiere = request.POST.get('filiere', '')
                details.save()

            elif type_compte == 'Employe':
                details.somme = request.POST.get('somme', '')
                details.departement = request.POST.get('departement', '')
                details.save()

            request.session['logged_username'] = username
            messages.success(request, 'Profil modifié avec succès.')
            return redirect('profil')

    return render(request, 'monface_app/modifier_profil.html', {
        'utilisateur': utilisateur,
        'details': details,
        'type_compte': type_compte
    })


def publication(request):
    utilisateur = get_logged_user(request)

    if not utilisateur:
        return redirect('login')

    if request.method == 'POST':
        form = PublicationForm(request.POST)

        if form.is_valid():
            Publication.objects.create(
                auteur=utilisateur,
                contenu=form.cleaned_data['contenu']
            )
            return redirect('home')
    else:
        form = PublicationForm()

    return render(request, 'monface_app/publication.html', {
        'form': form
    })


def like_publication(request, id):
    utilisateur = get_logged_user(request)

    if not utilisateur:
        return redirect('login')

    if request.method == 'POST':
        pub = get_object_or_404(Publication, id=id)

        if pub.likes.filter(id=utilisateur.id).exists():
            pub.likes.remove(utilisateur)
        else:
            pub.likes.add(utilisateur)

    return redirect(f'/#publication-{id}')

def ajouter_ami(request, id):
    utilisateur = get_logged_user(request)

    if not utilisateur:
        return redirect('login')

    if request.method == 'POST':
        ami = get_object_or_404(User, id=id)

        if ami.id != utilisateur.id:
            utilisateur.amis.add(ami)

    return redirect('home')


def supprimer_ami(request, id):
    utilisateur = get_logged_user(request)

    if not utilisateur:
        return redirect('login')

    if request.method == 'POST':
        ami = get_object_or_404(User, id=id)
        utilisateur.amis.remove(ami)

    return redirect('home')