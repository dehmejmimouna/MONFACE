from django.contrib import admin

# Register your models here.
from .models import Etudiant, Employe, Publication

admin.site.register(Etudiant)
admin.site.register(Employe)

class PublicationAdmin(admin.ModelAdmin):
    list_display = ('auteur', 'contenu', 'date_publication')
    list_filter = ('date_publication',)

admin.site.register(Publication, PublicationAdmin)
