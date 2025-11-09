a="chai"
first_char=a[0]
print(first_char) 
my_list="123456789"
print(my_list[2:5]) #last number does not get counted
print(my_list[0:6:2]) # 2 is for adding the hopings
print(my_list[:4]) # if we dont give starting index it will consider 0 as starting index
print(my_list[0:6:-1]) # -1 is for reversing the string
print(my_list[::-1]) # to reverse the whole string  
print(a.upper()) # to convert string to upper case
print(a.lower()) # to convert string to lower case
b="  hello  "
print(b.strip()) # to remove spaces from starting and ending
print(b.replace("h","j")) # to replace a character with another character
#string to list
chai="Ginger,lemon,masala,mint"
print(chai.split(",")) # it will convert string to list based on the separator we give
print(chai.find("masala")) # it will give the starting index of the substring
print(chai.count("a")) # it will count the number of occurrences of a character in the string
chai_type="masala"
cup=2
order="i ordered {}cups of {} chai"
print(order.format(cup,chai_type)) # to format the string with variables

#list to string
Types_chai=["Ginger","lemon","masala","mint"]
print("".join(Types_chai)) # it will convert list to string without any separator
print(",".join(Types_chai)) # it will convert list to string with , as separator        
print(" ".join(Types_chai))    # it will convert list to string with space as separator

#for finding the length of the string
print(len(chai))

#for printing the letters on eaxh separate line
for letter in chai:
    print(letter)

prath="he said \"hello\" to me"
print(prath)
