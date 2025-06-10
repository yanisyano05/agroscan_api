
from models import Disease


for disease in Disease.objects.all():
    if not disease.image and hasattr(disease, 'images') and disease.images.exists():
        first_gallery_image = disease.images.first()
        disease.image = first_gallery_image.image
        disease.save()
        print(f"✅ Image principale mise à jour pour : {disease.name}")
    else:
        print(f"ℹ️ Aucun changement pour : {disease.name}")
