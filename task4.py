
orders = [
    {
        "id": 101,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "Mouse", "quantity": 2, "price": 250}
        ]
    },
    {
        "id": 102,
        "customer": "Sara",
        "city": "Cairo",
        "items": [
            {"name": "Headphones", "quantity": 1, "price": 900}
        ]
    },
    {
        "id": 103,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "USB Cable", "quantity": 3, "price": 100}
        ]
    },
    {
        "id": 104,
        "customer": "Omar",
        "city": "Giza",
        "items": [
            {"name": "Mouse", "quantity": 1, "price": 250},
            {"name": "Monitor", "quantity": 1, "price": 3500}
        ]
    },
    {
        "id": 105,
        "customer": "Mona",
        "city": "Cairo",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "USB Cable", "quantity": 2, "price": 100}
        ]
    }
]

customers = set()
cities = set()
products = set()

for order in orders:
    customers.add(order["customer"])
    cities.add(order["city"])
    for item in order["items"]:
        products.add(item["name"])
print(f"{customers}and the number of set is  {len(customers)}")

print(f"{cities} and the number of set is {len(cities)} ")
print(f"{products} and the number of set is {len(products)}")        
L=[]
for order in orders:
    L.append((order ["id"],order["customer"],order["city"]))
    
for x,y,z in L:
    print(x,y,z)
orders_Prices={}
for order in orders:
    total=0
    for item in order["items"]:
        total+=item["quantity"]*item["price"]
    orders_Prices[order["id"]]=total

Total_Revenue=0 
for i in orders_Prices.values():
    Total_Revenue+=i
print(f"the Order Prices: {orders_Prices}")     
print(f"the Total_Revenue is : {Total_Revenue}")


expensive_orders=[orders_id for orders_id , total in orders_Prices.items() if total > 1000 ]

cairo_orders = [order["id"] for order in orders if order["city"] == "Cairo"]

customer_totals = {}
for order in orders:
    customer = order["customer"]
    customer_totals[customer] = customer_totals.get(customer, 0) + orders_Prices[order["id"]]
high_spending = {name: spent for name, spent in customer_totals.items() if spent > 1000}
print(f"Expensive Orders: {expensive_orders }")
print(f" cairo orders : {cairo_orders}")
print(f"High Spending Customers: {high_spending}")

ranking = sorted(customer_totals.items(), key=lambda pair: pair[1], reverse=True)

print("========== CUSTOMER RANKING ==========")
print("Rank  "  "Customer    " "Total Spending   ")
print("--------------------------------------")
for rank, (name, spent) in enumerate(ranking, start=1):
    print(F"{rank    }  {name       }   {spent   } ")