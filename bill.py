total = 0
items = 0
item_price = float(input("enter the item price : "))
while item_price != 0:
    total += item_price
    items += 1
    item_price = float(input("enter the item price : "))
discount = 0
if total>1000:
    discount = ((total/100)*20)
elif total>500:
    discount = ((total/100)*10)
 

print(f"items : {items}")
print(f"total : {total}")
print(f"discount : {discount}")
print(f"pay : {total-discount}")