orders = []
for i in range (5) :
    food = input(f"Enter Order {i + 1}: ")
    orders.append(food)
print("\nOriginal Orders:")
print(orders)
additional = input("\nEnter additional order: ")
orders.append(additional)
print("Updated Orders:")
print(orders)
prior = input("\nEnter priority order: ")
orders.insert(0, prior)
print("Updated Orders:")
print(orders)
search = input("\nSearch for an order: ")
if search in orders:
    print("Number of Occurrences:", orders.count(search))
    print("First Index:", orders.index(search))
else:
    print("Order not found.")
canc_ord = input("\nEnter order to cancel: ")
if canc_ord in orders:
    orders.remove(canc_ord)
    print("Updated Orders:")
    print(orders)
else:
    print("Order not found. Nothing was removed.")
if len(orders) > 0:
    removed = orders.pop()
    print("Last Order Removed:", removed)
else:
    print("There are no orders to remove.")
orders.sort()
print("\n===== FINAL ORDER REPORT =====")
print("Orders:", orders)
print("Total Remaining Orders:", len(orders)) 