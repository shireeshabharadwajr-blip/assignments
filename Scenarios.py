import math

restaurant = (6, 7)
partners = [
    {"id": "D101", "location": (12, 11), "status": "Available", "deliveries": 8, "rating": 5, "idle": 10},
    {"id": "D102", "location": (9, 8), "status": "Available", "deliveries": 4, "rating": 4, "idle": 25},
    {"id": "D103", "location": (9, 8), "status": "Busy", "deliveries": 4, "rating": 3, "idle": 0},
    {"id": "D104", "location": (11, 9), "status": "Available", "deliveries": 2, "rating": 5, "idle": 5}
]

available = [p for p in partners if p["status"] == "Available"]

available.sort(key=lambda p: (
    p["deliveries"], 
    -p["rating"], 
    math.dist(p["location"], restaurant), 
    -p["idle"]
))

if available:
    chosen = available[0]
    chosen["status"] = "Busy"
    chosen["deliveries"] += 1
    print(f"Delivery Assigned to {chosen['id']}")
else:
    print("Order placed in waiting queue.")

balance =10000
try:
    withdrawal = float(input("Enter the amount to withdraw: "))
    if withdrawal> balance:
        raise ValueError("Insufficient balance for this withdrawal.")
    balance -= withdrawal
    print(f"Withdrawal  is successful. New balance: ${balance:.2f}")
except ValueError as e:
    print(f"Error: {e}")