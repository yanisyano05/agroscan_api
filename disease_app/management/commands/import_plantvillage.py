import json
import re
from django.core.management.base import BaseCommand
from plantes.models import Plante, Categorie
from disease_app.models import Disease # Assurez-vous que Disease est importé du bon endroit
from django.contrib.auth import get_user_model

User = get_user_model() # Récupère le modèle utilisateur actif (ex: User par défaut de Django)

class Command(BaseCommand):
    help = "Import categories, plants, and diseases from PlantVillage labels, linking them to a specified user."

    def add_arguments(self, parser):
        parser.add_argument(
            '--user_id',
            type=int,
            help='ID of the user to associate with the imported plants. Required if Plante.utilisateur is not nullable.',
            required=False # Optionnel si vous voulez gérer un utilisateur par défaut
        )

    def handle(self, *args, **kwargs):
        user_id = kwargs['user_id']
        user_for_import = None

        if user_id:
            try:
                user_for_import = User.objects.get(id=user_id)
                self.stdout.write(self.style.SUCCESS(f"Using user '{user_for_import.username}' (ID: {user_for_import.id}) for import."))
            except User.DoesNotExist:
                self.stderr.write(self.style.ERROR(f"Error: User with ID {user_id} does not exist."))
                return
        else:
            # OPTIONNEL: Gérer un utilisateur par défaut si aucun ID n'est fourni
            # Par exemple, trouver le premier superutilisateur ou créer un utilisateur par défaut
            try:
                user_for_import = User.objects.filter(is_superuser=True).first()
                if user_for_import:
                    self.stdout.write(self.style.WARNING(f"No user_id provided. Using first superuser '{user_for_import.username}' (ID: {user_for_import.id})."))
                else:
                    # Alternative : créer un utilisateur par défaut si aucun superuser n'existe
                    # user_for_import = User.objects.create_user('import_user', 'import@example.com', 'defaultpassword')
                    # self.stdout.write(self.style.WARNING("No user_id provided and no superuser found. Created 'import_user'."))
                    self.stderr.write(self.style.ERROR("Error: No user_id provided and no superuser found. Cannot import plants without an associated user."))
                    return
            except Exception as e:
                self.stderr.write(self.style.ERROR(f"Error getting default user: {e}"))
                return


        # Chemin vers ton fichier JSON contenant les labels (à adapter)
        try:
            with open('disease_app/management/plant_labels.json', 'r') as f:
                labels_data = json.load(f)
        except FileNotFoundError:
            self.stderr.write(self.style.ERROR(
                "Error: plant_labels.json not found at disease_app/management/plant_labels.json"
            ))
            return
        except json.JSONDecodeError:
            self.stderr.write(self.style.ERROR(
                "Error: Could not decode JSON from plant_labels.json. Check file format."
            ))
            return

        for item in labels_data:
            label = item.get('label')
            if not label:
                self.stdout.write(self.style.WARNING(f"Skipping item with missing 'label': {item}"))
                continue

            # --- 1. Extraire le nom de la plante et de la maladie ---
            match = re.match(r'([^,_]+(?:,[ _][^_]+)*?)_?(.*)', label)

            if match:
                plant_name_raw = match.group(1)
                plant_name_cleaned = plant_name_raw.replace(',_', '_').replace(',', '_').strip()
                disease_name_raw = match.group(2)
                disease_name = disease_name_raw if disease_name_raw else 'healthy'
            else:
                plant_name_cleaned = label.strip()
                disease_name = 'healthy'

            # Gérer le cas spécifique 'Orange_Haunglongbing_(Citrus_greening)'
            if plant_name_cleaned == "Orange" and "Haunglongbing" in disease_name:
                 disease_name = "Haunglongbing_(Citrus_greening)"


            self.stdout.write(f"Processing label: {label} -> Plant: {plant_name_cleaned}, Disease: {disease_name}")

            # --- 2. Récupérer ou créer la Catégorie ---
            category_obj, created_cat = Categorie.objects.get_or_create(nom=plant_name_cleaned)
            if created_cat:
                self.stdout.write(self.style.SUCCESS(f"  Created category: {category_obj.nom}"))

            # --- 3. Récupérer ou créer la Plante, en lui associant la catégorie ET l'utilisateur ---
            plant_obj, created_plant = Plante.objects.get_or_create(
                nom=plant_name_cleaned,
                defaults={
                    'categorie': category_obj,
                    'utilisateur': user_for_import, # <--- C'est ici que l'utilisateur est ajouté
                    # 'image': None, # Le champ image est Nullable, donc pas besoin de le fournir ici
                }
            )
            if not created_plant:
                # Si la plante existe déjà, on vérifie si la catégorie ou l'utilisateur doivent être mis à jour
                needs_update = False
                if plant_obj.categorie != category_obj:
                    plant_obj.categorie = category_obj
                    needs_update = True
                    self.stdout.write(self.style.WARNING(f"  Updating category for existing plant: {plant_obj.nom}"))
                if plant_obj.utilisateur != user_for_import:
                    plant_obj.utilisateur = user_for_import
                    needs_update = True
                    self.stdout.write(self.style.WARNING(f"  Updating user for existing plant: {plant_obj.nom}"))
                if needs_update:
                    plant_obj.save()
            else:
                self.stdout.write(self.style.SUCCESS(f"  Created plant: {plant_obj.nom} linked to category: {category_obj.nom} and user: {user_for_import.username}"))


            # --- 4. Récupérer ou créer la Maladie ---
            final_disease_name = disease_name
            # Si le dataset a une entrée comme 'Apple_healthy' et 'Tomato_healthy',
            # et que votre modèle Disease a 'name' comme unique=True,
            # vous pourriez vouloir un nom de maladie plus spécifique comme 'Apple_healthy_state'
            # mais pour l'instant, 'healthy' sera une seule entrée 'Disease' pour toutes les plantes saines.
            # Si vous voulez des entrées de maladie distinctes pour 'healthy' par plante,
            # alors Disease.name ne devrait pas être unique, ou vous devriez le nommer différemment.

            disease_obj, created_disease = Disease.objects.get_or_create(
                name=final_disease_name,
                defaults={
                    'description': f'Description à compléter pour {final_disease_name}.',
                    'symptoms': f'Symptômes à compléter pour {final_disease_name}.',
                    'treatment': f'Traitement à compléter pour {final_disease_name}.',
                }
            )
            if created_disease:
                self.stdout.write(self.style.SUCCESS(f"  Created disease: {disease_obj.name}"))

            # --- 5. Lier la maladie à la plante (relation ManyToMany) ---
            # Si 'plants' est un ManyToManyField sur le modèle Disease:
            if plant_obj not in disease_obj.plants.all():
                disease_obj.plants.add(plant_obj)
                self.stdout.write(self.style.SUCCESS(f"  Linked disease '{disease_obj.name}' to plant '{plant_obj.nom}'"))

        self.stdout.write(self.style.SUCCESS("\nImport terminé avec succès !"))