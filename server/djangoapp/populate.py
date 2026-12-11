from .models import CarMake, CarModel


def initiate():
    makes = [
        ("NISSAN", "Japanese", ["Pathfinder", "Qashqai", "XTRAIL"]),
        ("Mercedes", "German", ["A-Class", "C-Class", "E-Class"]),
        ("Audi", "German", ["A4", "A5", "A6"]),
        ("Kia", "Korean", ["Sorrento", "Carnival", "Cerato"]),
        ("Toyota", "Japanese", ["Corolla", "Camry", "Kluger"]),
    ]
    sedans = ["Cerato", "Corolla", "Camry"]
    dealer_id = 1
    for make_name, country, models in makes:
        car_make = CarMake.objects.create(
            name=make_name,
            description=f"Great cars. {country} technology")
        for name in models:
            CarModel.objects.create(
                car_make=car_make,
                name=name,
                type="SEDAN" if name in sedans else "SUV",
                year=2023,
                dealer_id=dealer_id)
            dealer_id += 1
