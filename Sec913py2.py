# Handling Json
products = [
    {"name": "Laptop", "Price": 70000},
    {"name": "Mobile", "Price": 20000},
    {"name": "Tablet", "Price": 30000},
    {"name": "Headphones", "Price": 2000}
]
# define range
min_price = int(input("Enter min Price:  "))
max_price = int(input("Enter max Price:  "))
# Filter product
filtered = [p for p in products if min_price <= p["Price"] <= max_price] 

#sort by price (ascending)
sorted_products = sorted(filtered, key=lambda x: x["Price"])

#display results
for p in sorted_products:
    print(p["name"], "-", p["Price"]) 
