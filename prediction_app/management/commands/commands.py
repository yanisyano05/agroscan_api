import json
import os
from django.core.management.base import BaseCommand

from disease_app.models import Disease

class Command(BaseCommand):
    help = 'Charge les données de maladies, symptômes, descriptions et traitements depuis des fichiers JSON.'

    def handle(self, *args, **options):
        # Définir le chemin vers le dossier 'data'
        # Confirmez à nouveau ce chemin si le dossier 'data' n'est PAS dans prediction_app
        data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data')

        # Chemins complets des fichiers JSON (VÉRIFIEZ LES NOMS DE FICHIERS ICI !)
        symptoms_file = os.path.join(data_dir, 'symptoms_data.json')
        descriptions_file = os.path.join(data_dir, 'disease_descriptions.json')
        treatments_file = os.path.join(data_dir, 'disease_treatments.json')
        common_names_file = os.path.join(data_dir, 'common_names.json')

        self.stdout.write(self.style.SUCCESS(f"Tentative de chargement des données depuis: {data_dir}"))

        # --- Charger les données depuis les fichiers JSON ---
        all_symptoms = self._load_json_file(symptoms_file)
        all_descriptions = self._load_json_file(descriptions_file)
        all_treatments = self._load_json_file(treatments_file)
        all_common_names = self._load_json_file(common_names_file)

        # DEBUGGING: Afficher le nombre d'éléments chargés par chaque fichier
        self.stdout.write(f"  - Fichier {os.path.basename(symptoms_file)} chargé: {len(all_symptoms) if all_symptoms else '0'} éléments.")
        self.stdout.write(f"  - Fichier {os.path.basename(descriptions_file)} chargé: {len(all_descriptions) if all_descriptions else '0'} éléments.")
        self.stdout.write(f"  - Fichier {os.path.basename(treatments_file)} chargé: {len(all_treatments) if all_treatments else '0'} éléments.")
        self.stdout.write(f"  - Fichier {os.path.basename(common_names_file)} chargé: {len(all_common_names) if all_common_names else '0'} éléments.")


        if not all_symptoms or not all_descriptions or not all_treatments or not all_common_names:
            self.stdout.write(self.style.ERROR("Erreur: Un ou plusieurs fichiers JSON n'ont pas pu être chargés ou sont vides. Vérifiez les chemins, les noms de fichiers et le format."))
            return

        # --- Parcourir chaque maladie et l'insérer/mettre à jour ---
        for item_cn in all_common_names:
            disease_name = item_cn['maladie']
            common_name = item_cn['nom_commun']

            description_obj = next((item for item in all_descriptions if item['maladie'] == disease_name), None)
            symptoms_obj = next((item for item in all_symptoms if item['maladie'] == disease_name), None)
            treatments_obj = next((item for item in all_treatments if item['maladie'] == disease_name), None)

            description_text = description_obj['description'] if description_obj else ""
            symptoms_list = symptoms_obj['symptomes'] if symptoms_obj and 'symptomes' in symptoms_obj else [] # Sécuriser l'accès à 'symptomes'
            treatments_list = treatments_obj['traitements'] if treatments_obj and 'traitements' in treatments_obj else [] # Sécuriser l'accès à 'traitements'

            # DEBUGGING: Afficher les traitements trouvés pour la maladie avant sérialisation
            self.stdout.write(f"  -> Pour '{disease_name}': traitements bruts trouvés: {treatments_list}")

            # Sérialiser les listes de symptômes et traitements en chaînes JSON
            symptoms_json = json.dumps(symptoms_list, ensure_ascii=False)
            treatments_json = json.dumps(treatments_list, ensure_ascii=False)

            # DEBUGGING: Afficher la chaîne JSON finale pour les traitements
            self.stdout.write(f"  -> Pour '{disease_name}': traitements JSON final: {treatments_json[:100]}...") # Affiche les 100 premiers caractères

            # Créer ou mettre à jour l'objet Disease
            disease, created = Disease.objects.update_or_create(
                name=disease_name,
                defaults={
                    'common_name': common_name,
                    'description': description_text,
                    'symptoms': symptoms_json,
                    'treatment': treatments_json,
                }
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f"  -> Créé: {disease.name}"))
            else:
                self.stdout.write(self.style.WARNING(f"  -> Mis à jour: {disease.name}"))
            
            # DEBUGGING: Afficher le contenu du champ 'treatment' TEL QU'IL EST DANS LA BDD après insertion/update
            # Recharge l'objet pour s'assurer de récupérer la valeur la plus récente de la BDD
            reloaded_disease = Disease.objects.get(pk=disease.pk)
            self.stdout.write(f"  -> Dans la BDD '{reloaded_disease.name}' (ID {reloaded_disease.id}), champ 'treatment': {reloaded_disease.treatment[:100]}...")


        self.stdout.write(self.style.SUCCESS("\nToutes les données de maladies ont été traitées !"))

    def _load_json_file(self, file_path):
        """Fonction utilitaire pour charger un fichier JSON."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f"Le fichier n'existe pas: {file_path}"))
            return None
        except json.JSONDecodeError:
            self.stdout.write(self.style.ERROR(f"Erreur de format JSON dans le fichier: {file_path}"))
            return None