orders = [
    {"id": 101, "amount": 1200, "status": "Delivered"},
    {"id": 102, "amount": 2500, "status": "Pending"},
    {"id": 103, "amount": 1800, "status": "Delivered"},
    {"id": 104, "amount": 900, "status": "Cancelled"},
    {"id": 105, "amount": 3200, "status": "Delivered"}
]

delivered_status=0
pending_status=0
cancelled_status=0
total_amount=0
delivered_amount= orders[0]
total_delivered_amount=0
highest_amount=orders[0]
average_amount = 0
# Prints each order's id, amount, and status.
for order in orders:
    print("Order Details:",order["id"],order["amount"],order["status"])
# Counts how many orders are:- Delivered Pending Cancelled
    if order["status"]=="Delivered":
        delivered_status+=1
    elif order["status"]=="Pending":
        pending_status+=1
    else:
        cancelled_status+=1
# Calculates the total amount of delivered orders only.
    if order["status"]=="Delivered":
        delivered_amount=order["amount"]
        total_delivered_amount+=delivered_amount

    total_amount+=order["amount"]
    average_amount= total_amount / len(orders)
# Finds the order with the highest amount manually using a loop.
    if order["amount"] > highest_amount["amount"]:
        highest_amount=order
# Prints all orders whose amount is greater than the average.
    if order["amount"] > average_amount:
        print(order["id"],order["amount"],order["status"])

print("Total Delivered amount:",total_delivered_amount)
print("Highest amount",highest_amount)
# Calculates the average amount of all orders.
print("Average Amount:",average_amount)



