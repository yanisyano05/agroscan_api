import csv
import os
import django

from disease_app.models import Disease

# 🔁 Adapter ce chemin à ton projet Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "agroscanapi.settings")
django.setup()



# 🛣️ Chemins vers tes fichiers CSV
BASE_DIR = "chemin/vers/tes/fichiers"
desc_file = os.path.join(BASE_DIR, "descriptions.csv")
symptoms_file = os.path.join(BASE_DIR, "symptoms.csv")
treatments_file = os.path.join(BASE_DIR, "treatments.csv")

# 🚀 Mise à jour des descriptions
def update_descriptions():
    with open(desc_file, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                disease = Disease.objects.get(id=row['disease_id'])
                disease.description = row['description']
                disease.save()
            except Disease.DoesNotExist:
                print(f"⚠️ Maladie avec ID {row['disease_id']} non trouvée.")

# 🚀 Mise à jour des symptômes
def update_symptoms():
    with open(symptoms_file, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                disease = Disease.objects.get(id=row['disease_id'])
                symptoms = [row[f"symptom_{i}"] for i in range(1, 10) if f"symptom_{i}" in row and row[f"symptom_{i}"]]
                disease.symptoms = ", ".join(symptoms)
                disease.save()
            except Disease.DoesNotExist:
                print(f"⚠️ Maladie avec ID {row['disease_id']} non trouvée.")

# 🚀 Mise à jour des traitements
def update_treatments():
    with open(treatments_file, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                disease = Disease.objects.get(id=row['disease_id'])
                treatments = [row[f"treatment_{i}"] for i in range(1, 10) if f"treatment_{i}" in row and row[f"treatment_{i}"]]
                disease.treatment = ", ".join(treatments)
                disease.save()
            except Disease.DoesNotExist:
                print(f"⚠️ Maladie avec ID {row['disease_id']} non trouvée.")

if __name__ == "__main__":
    update_descriptions()
    update_symptoms()
    update_treatments()
    print("✅ Mise à jour des maladies terminée.")
