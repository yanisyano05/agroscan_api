
import json
from unicodedata import category

from backend.agroscanapi.disease_app.models import Disease
from backend.agroscanapi.plantes.models import Categorie, Plante, User

default_user = User.objects.filter(is_superuser=True).first()
if not default_user:
    raise Exception("Aucun utilisateur admin trouvé, créez-en un avant d'importer.")
  
data = {
  "plantes_par_categorie_et_maladie": {
    "Arbres fruitiers": {
      "Pommier": [
        "Tavelure du pommier (Apple_scab)",
        "Pourriture noire du pommier (Apple_black_rot)",
        "Rouille du cèdre-pommier (Apple_cedar_apple_rust)",
        "Pommier sain (Apple_healthy)"
      ],
      "Cerisier": [
        "Oïdium du cerisier (Cherry_powdery_mildew)",
        "Cerisier sain (Cherry_healthy)"
      ],
      "Pêcher": [
        "Tache bactérienne du pêcher (Peach_bacterial_spot)",
        "Pêcher sain (Peach_healthy)"
      ],
      "Oranger": [
        "Haunglongbing (Citrus_greening)"
      ]
    },
    "Céréales": {
      "Maïs": [
        "Maladie de la tache grise du maïs (Corn_gray_leaf_spot)",
        "Rouille commune du maïs (Corn_common_rust)",
        "Brûlure des feuilles du maïs (Corn_northern_leaf_blight)",
        "Maïs sain (Corn_healthy)"
      ]
    },
    "Vigne": {
      "Vigne": [
        "Pourriture noire de la vigne (Grape_black_rot)",
        "Rougeole noire de la vigne (Grape_black_measles)",
        "Tache foliaire de la vigne (Isariopsis_leaf_spot)",
        "Vigne saine (Grape_healthy)"
      ]
    },
    "Légumes": {
      "Poivron": [
        "Tache bactérienne du poivron (Pepper,_bell_bacterial_spot)",
        "Poivron sain (Pepper,_bell_healthy)"
      ],
      "Pomme de terre": [
        "Mildiou précoce de la pomme de terre (Potato_early_blight)",
        "Mildiou tardif de la pomme de terre (Potato_late_blight)",
        "Pomme de terre saine (Potato_healthy)"
      ],
      "Courge": [
        "Oïdium de la courge (Squash_powdery_mildew)"
      ],
      "Tomate": [
        "Tache bactérienne de la tomate (Tomato_bacterial_spot)",
        "Mildiou précoce de la tomate (Tomato_early_blight)",
        "Mildiou tardif de la tomate (Tomato_late_blight)",
        "Moisissure des feuilles de la tomate (Tomato_leaf_mold)",
        "Tache septorienne de la feuille de tomate (Tomato_septoria_leaf_spot)",
        "Acariens de la tomate (Tomato_spider_mites_two-spotted_spider_mite)",
        "Tache cible de la tomate (Tomato_target_spot)",
        "Virus de la mosaïque de la tomate (Tomato_mosaic_virus)",
        "Virus de l'enroulement foliaire jaune de la tomate (Tomato_yellow_leaf_curl_virus)",
        "Tomate saine (Tomato_healthy)"
      ]
    },
    "Petits fruits": {
      "Fraisier": [
        "Brûlure des feuilles du fraisier (Strawberry_leaf_scorch)",
        "Fraisier sain (Strawberry_healthy)"
      ],
      "Framboisier": [
        "Framboisier sain (Raspberry_healthy)"
      ],
      "Myrtillier": [
        "Myrtillier sain (Blueberry_healthy)"
      ]
    },
    "Légumineuses": {
      "Soja": [
        "Soja sain (Soy_healthy)"
      ]
    }
  }
}


for cat_name, plantes_dict in data.items():
    categorie_obj, _ = Categorie.objects.get_or_create(nom=cat_name)

    for plante_name, maladies_list in plantes_dict.items():
        plante_obj, created = Plante.objects.get_or_create(
            nom=plante_name,
            utilisateur=default_user,
            defaults={'categorie': categorie_obj}
        )
        if not created and plante_obj.categorie != categorie_obj:
            plante_obj.categorie = categorie_obj
            plante_obj.save()

        for maladie_full_name in maladies_list:
            # Extraire le nom interne entre parenthèses
            # Exemple: "Tavelure du pommier (Apple_scab)" => "Apple_scab"
            try:
                internal_name = maladie_full_name.split('(')[1].strip(')')
            except IndexError:
                internal_name = maladie_full_name  # fallback si pas de parenthèse

            disease_obj, _ = Disease.objects.get_or_create(name=internal_name, defaults={'common_name': maladie_full_name})
            disease_obj.plants.add(plante_obj)
            disease_obj.save()
