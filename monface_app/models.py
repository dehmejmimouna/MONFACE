from django.db import models


class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)
    date_inscription = models.DateTimeField(auto_now_add=True)
    amis = models.ManyToManyField('self', blank=True, symmetrical=True)

    def __str__(self):
        return f"Nom Utilisateur : {self.username} - Email : {self.email}"


class Etudiant(User):
    cne = models.CharField(unique=True, max_length=10)
    filiere = models.CharField(max_length=50)

    def __str__(self):
        return f"Nom Etudiant : {self.username} - CNE : {self.cne} - Filiere : {self.filiere}"


class Employe(User):
    somme = models.CharField(unique=True, max_length=50)
    departement = models.CharField(max_length=50)

    def __str__(self):
        return f"Nom Employe : {self.username} - Departement : {self.departement}"


class Publication(models.Model):
    auteur = models.ForeignKey(User, on_delete=models.CASCADE)
    contenu = models.TextField()
    date_publication = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='publications_aimees', blank=True)

    def __str__(self):
        return f"Publication de {self.auteur.username}"