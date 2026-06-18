import csv
from api.models import Restaurant

Restaurant.objects.all().delete()

with open('api/food.csv', newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)

    for row in reader:
        Restaurant.objects.create(
            name=row['name'],
            price=int(row['price']),
            rating=float(row['rating']),
            location=row['location'],
            cuisine=row['cuisine']
        )
print("CSV data loaded successfully!")