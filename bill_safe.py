try:
    items_count = int(input("how many items: "))
except ValueError:
    print("Please enter a number like 3.")
    exit()


total = 0
discount = 0

if items_count == 0:
    print("No Items")
elif items_count<0:
    print("Items count never be less than 0")
else:
    for i in range(items_count):
        while True:
            try:
                price = int(input(f"enter the price of item {i+1} : "))
                total += price
                break
            except ValueError:
                print("Invalid price, try again.")
         
            


if total>0:         
    print(f"Total : {total}")
   

if total>1000:
   discount = (total/100)*10
else:
   discount = 0

if total>0:
    print(f"Discount : {discount}")

final_amount = total - discount

if total>0:
    print(f"Final amount : {final_amount}")

    
    