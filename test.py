products = [
  {"id": "p1", "name": "Laptop", "category": "Electronics", "price": 1200},
  {"id": "p2", "name": "Mouse", "category": "Electronics", "price": 25},
  {"id": "p3", "name": "Keyboard", "category": "Electronics", "price": 75},
  {"id": "p4", "name": "T-Shirt", "category": "Apparel", "price": 20},
  {"id": "p5", "name": "Monitor", "category": "Electronics", "price": 300},
  {"id": "p6", "name": "Jeans", "category": "Apparel", "price": 50}
]
targetCategory = "Apparel"

filtered_products = []
for product in products:
    if product["category"] == targetCategory:
        filtered_products.append(product)

print(filtered_products)