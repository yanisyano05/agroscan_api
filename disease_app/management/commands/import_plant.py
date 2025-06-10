import json
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model

from disease_app.models import Disease
from plantes.models import Categorie, Plante

User = get_user_model()

class Command(BaseCommand):
    help = 'Importer plantes, catégories et maladies depuis un fichier JSON en spécifiant un user_id'

    def add_arguments(self, parser):
        parser.add_argument(
            '--user_id',
            type=int,
            required=True,
            help='ID de l’utilisateur à qui seront associés les objets Plante'
        )
        parser.add_argument(
            '--json_file',
            type=str,
            required=True,
            help='Chemin vers le fichier JSON à importer'
        )

    def handle(self, *args, **options):
        user_id = options['user_id']
        json_file = options['json_file']

        # 🛡 Sécurité : user_id ne doit pas être 0
        if user_id == 0:
            raise CommandError("❌ L'ID utilisateur ne peut pas être 0. MySQL ne permet pas cette valeur pour une clé primaire AutoField.")

        try:
            user = User.objects.get(pk=user_id)
        except User.DoesNotExist:
            raise CommandError(f"❌ Aucun utilisateur trouvé avec l'ID {user_id}")

        self.stdout.write(self.style.NOTICE(f"✅ Import en cours avec l'utilisateur : {user.username} (ID {user.id})"))

        # 📂 Lecture du fichier JSON
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except FileNotFoundError:
            raise CommandError(f"❌ Fichier JSON introuvable : {json_file}")
        except json.JSONDecodeError:
            raise CommandError(f"❌ Erreur de lecture JSON dans le fichier : {json_file}")

        plantes_par_categorie_et_maladie = data.get('plantes_par_categorie_et_maladie', {})

        for categorie_nom, plantes_dict in plantes_par_categorie_et_maladie.items():
            if not categorie_nom:
                continue

            categorie_obj, created = Categorie.objects.get_or_create(nom=categorie_nom)
            if created:
                self.stdout.write(f"🆕 Création de la catégorie : {categorie_nom}")

            for plante_nom, maladies_list in plantes_dict.items():
                if not plante_nom:
                    continue

                plante_obj, created = Plante.objects.get_or_create(
                    nom=plante_nom,
                    categorie=categorie_obj,
                    utilisateur=user
                )
                if created:
                    self.stdout.write(f"🪴 Création de la plante : {plante_nom} dans la catégorie {categorie_nom}")

                for maladie_nom in maladies_list:
                    if not maladie_nom:
                        continue

                    # 🎯 Extraction du nom interne de la maladie
                    start = maladie_nom.find('(')
                    end = maladie_nom.find(')')
                    if start != -1 and end != -1 and end > start:
                        disease_name = maladie_nom[start+1:end].strip()
                        common_name = maladie_nom[:start].strip()
                    else:
                        disease_name = maladie_nom.strip()
                        common_name = maladie_nom.strip()

                    # 📌 Création ou récupération de la maladie
                    disease_obj, created = Disease.objects.get_or_create(name=disease_name)
                    if created:
                        disease_obj.common_name = common_name
                        disease_obj.save()
                        self.stdout.write(f"🦠 Création de la maladie : {disease_name} ({common_name})")

                    # 🔗 Lier la maladie à la plante si ce n’est pas déjà fait
                    if not disease_obj.plants.filter(pk=plante_obj.pk).exists():
                        disease_obj.plants.add(plante_obj)
                        self.stdout.write(f"🔗 Association de '{disease_name}' à la plante '{plante_nom}'")

        self.stdout.write(self.style.SUCCESS("🎉 Import terminé avec succès."))
