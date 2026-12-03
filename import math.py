import math

# Input data from the table and restaurant location
restaurant = (6, 7)
partners = [
    {"id": "D101", "location": (12, 11), "status": "Available", "deliveries": 8, "rating": 5, "idle": 10},
    {"id": "D102", "location": (9, 8), "status": "Available", "deliveries": 4, "rating": 4, "idle": 25},
    {"id": "D103", "location": (9, 8), "status": "Busy", "deliveries": 4, "rating": 3, "idle": 0},
    {"id": "D104", "location": (11, 9), "status": "Available", "deliveries": 2, "rating": 5, "idle": 5}
]

# Step 1: Filter available partners
available = [p for p in partners if p["status"] == "Available"]

# Step 2: Sort based on business rules
# Rules: fewest deliveries -> highest rating -> nearest distance -> longest idle time
available.sort(key=lambda p: (
    p["deliveries"], 
    -p["rating"], 
    math.dist(p["location"], restaurant), 
    -p["idle"]
))

# Step 3: Assign and update
if available:
    chosen = available[0]
    chosen["status"] = "Busy"
    chosen["deliveries"] += 1
    print(f"Delivery Assigned to {chosen['id']}")
else:
    print("Order placed in waiting queue.")