# import_plantes.py
import os
import django
import json

# Configure Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'agroscanapi.settings') # Remplacez 'agroscan_project' par le nom de votre projet
django.setup()


from plantes.models import Plante, Categorie # Remplacez 'plantes' par le nom de votre application

def import_plante_data(json_file_path):
    with open(json_file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    for item in data:
        # Tente de récupérer la catégorie existante
        categorie_obj, created_cat = Categorie.objects.get_or_create(id=item['categorie_id'])
        # Si vous n'avez pas de champ 'nom' unique pour Categorie ou si vous voulez être plus robuste,
        # vous devriez gérer la catégorie par son nom ou vous assurer que l'ID est valide.
        # Ici, on suppose que l'ID existe déjà ou peut être créé avec un nom par défaut si nécessaire.
        
        # Vérifiez si la plante existe déjà par son nom
        # Si elle existe, mettez à jour ses champs. Si elle n'existe pas, créez-la.
        plante, created = Plante.objects.update_or_create(
            nom=item['nom'],
            defaults={
                'chimical_name': item.get('chimical_name'), # Utilisez .get() pour gérer les cas où la clé n'existe pas
                'description': item.get('description'),
                'image': item.get('image'),
                'categorie': categorie_obj, # Assurez-vous que Categorie est bien un ForeignKey
                'utilisateur_id': item.get('utilisateur_id'),
            }
        )

        if created:
            print(f"Plante '{plante.nom}' créée.")
        else:
            print(f"Plante '{plante.nom}' mise à jour.")

if __name__ == "__main__":
    # Assurez-vous que le chemin vers votre fichier JSON est correct
    json_file = 'plantes_data.json' # Si le fichier est à la racine de votre projet
    # Ou 'plantes/plantes_data.json' si vous l'avez mis dans le dossier de l'app 'plantes'

    import_plante_data(json_file)
    print("Importation des données des plantes terminée.")