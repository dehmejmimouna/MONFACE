from django.shortcuts import render, redirect
from monface_app.models import User, Etudiant, Publication
from monface_app.forms import LoginForm, InscriptionEtudiantForm, PublicationForm

def home(request):
    user_id = request.session.get('logged_user_id')

    publications = Publication.objects.all().order_by('-date_publication')

    return render(request, 'monface_app/home.html', {
        'publications': publications,
        'nom_utilisateur': request.session.get('logged_username'),
        'statut': 'Membre MonFace'
    })

def profil(request):
    user_id = request.session.get('logged_user_id')
    if not user_id:
        return redirect('login')
    try:
        utilisateur = Etudiant.objects.get(id=user_id)
    except Etudiant.DoesNotExist:
        return redirect('login')

    return render(request, 'monface_app/profil.html', {
        'utilisateur': utilisateur,
        'statut': 'Membre MonFace'
    })


def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            utilisateur = Etudiant.objects.filter(
                email=email,
                password=password
            ).first()
            if utilisateur:
                request.session['logged_user_id'] = utilisateur.id
                request.session['logged_username'] = utilisateur.username
                return redirect('home')
            form.add_error(None, 'Email ou mot de passe incorrect.')
    else:
        form = LoginForm()
    return render(request, 'monface_app/login.html', {
        'form': form
    })

def register(request):
    if request.method == 'POST':
        form = InscriptionEtudiantForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = InscriptionEtudiantForm()

    return render(request, 'monface_app/register.html', {
        'form': form
    })


def logout(request):
    request.session.flush()
    return redirect('login')


def publication(request):
    if not request.session.get('logged_user_id'):
        return redirect('login')

    if request.method == 'POST':
        form = PublicationForm(request.POST)

        if form.is_valid():
            pub = form.save(commit=False)
            pub.auteur_id = request.session['logged_user_id']
            pub.save()
            return redirect('home')

    else:
        form = PublicationForm()

    return render(request, 'monface_app/publication.html', {
        'form': form
    })
def home(request):
    user_id = request.session.get('logged_user_id')

    if not user_id:
        return redirect('login')

    publications = Publication.objects.all().order_by('-date_publication')

    return render(request, 'monface_app/home.html', {
        'publications': publications,
        'nom_utilisateur': request.session.get('logged_username'),
        'statut': 'Membre MonFace'
    })
from django.shortcuts import get_object_or_404, redirect
def get_logged_user_from_request(request):
    user_id = request.session.get('logged_user_id')

    if user_id:
        return User.objects.filter(id=user_id).first()

    return None

def like_publication(request, id):
    if request.method == 'POST':
        publication = get_object_or_404(Publication, id=id)
        user = get_logged_user_from_request(request)

        if user:
            if user in publication.likes.all():
                publication.likes.remove(user)
            else:
                publication.likes.add(user)

    return redirect('home')
def modifier_profil(request):
    user_id = request.session.get('logged_user_id')

    if not user_id:
        return redirect('login')

    try:
        utilisateur = Etudiant.objects.get(id=user_id)
    except Etudiant.DoesNotExist:
        return redirect('login')

    if request.method == 'POST':
        utilisateur.email = request.POST.get('email')
        utilisateur.cne = request.POST.get('cne')
        utilisateur.filiere = request.POST.get('filiere')

        utilisateur.save()

        return redirect('profil')

    return render(request, 'monface_app/modifier_profil.html', {
        'utilisateur': utilisateur
    })