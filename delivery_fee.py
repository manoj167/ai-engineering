order = float(input("enter your order amount : "))
delivery_fee = 0
if order>=500:
    print("free delivery")
elif (order>=200):
    delivery_fee = 10
    print("10 rupees delivery fee")
else:
    delivery_fee = 20
    print("20 rupees delivery fee")

print(f"your delivery charge {delivery_fee}")
print(f'total to pay {order+delivery_fee}')