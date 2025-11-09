age =int(input("Enter your age: ")  )
day=str(input("enter the day:"))
price=12 if age>=18 else 8
print(price)

if day=="wednesday":
    price=price-2
    print("discounted price:$",price)