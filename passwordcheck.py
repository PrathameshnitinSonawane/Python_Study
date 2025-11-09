password=str(input("enter the password: "))
if len(password)<8:
    strength="weak"
elif len(password)<12:
    strength="medium"
else:
    strength="strong"

print("the password strength is",strength)        