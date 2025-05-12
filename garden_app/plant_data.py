from garden_app.models import Plant

def create_plants():
    plants = [
        {"name": "Tomate", "category": "maraicher"},
        {"name": "Piment", "category": "maraicher"},
        {"name": "Oignon", "category": "maraicher"},
        {"name": "Laitue", "category": "maraicher"},
        {"name": "Igname", "category": "tubercule"},
        {"name": "Manioc", "category": "tubercule"},
        {"name": "Orangier", "category": "fruitier"},
        {"name": "Manguier", "category": "fruitier"},
        {"name": "Bananier", "category": "fruitier"},
    ]

    for plant in plants:
        Plant.objects.get_or_create(name=plant["name"], category=plant["category"])
        print(f"✅ {plant['name']} insérée")

if __name__ == "__main__":
    create_plants()
