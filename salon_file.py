for i in range(3):
    customer_name = input("Customer name: ")
    with open("customers.txt","a") as f:
        f.write(f"{customer_name}\n")

def show_customers(filename):
    try:
        with open(filename,"r") as f:
            i=1
            for line in f:
                print(f"{i}. {line.strip()}")
                i=i+1
    except FileNotFoundError:
        print("No customers yet.")

show_customers("customers.txt")
show_customers("old_customers.txt")


