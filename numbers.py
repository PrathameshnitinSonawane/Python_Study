# repr("'hi'")
# print("hi")
# print(repr("hi"))
# str("chai")
# print(str("chai"))

# import math
# math.floor(3.8) #gives the value below the number(lower value)
# math.ceil(3.2)#give the value above the number(grater value)
# math.trunc(2.5)#this goes to the cneter of numbber lline i.e 0
# >>> 0o20
# 16      for octal numbers
# >>> 0xff
# 255 for hexadecimal numbers
# >>> 0b1010
# 10 for binary numbers
# >>> oct(64)
# '0o100'
# >>> hex(64)
# '0x40'
# >>> bin(64)
# '0b1000000'
# >>> int('64',8)
# 52
# >>> int('64',16)
# 100
#bit shift operators
# >>> x=1
# >>> x<<2
# 4
#  this is the left shift operator it shifts the bits to left and fills 0 from right
import random
print(random.random())
print(random.randint(1,100))#prints the random integer between 1 to 100
print(random.choice(['apple','banana','cherry']))#prints random value from the list
l1=["apple","banana","cherry","mango"]
random.shuffle(l1)#shuffles the list randomly
print(l1)

# #for decimal pracision
# from decimal import Decimal
# Decimal(0.1)+Decimal(0.2)+Decimal(0.3)

#fro fractional values
from fractions import Fraction
Fraction(1,3)+Fraction(2,3)
 #true +5 =6

 #bit shift operators
a = 5        # binary: 0000 0101
b = a << 1   # shift left by 1 bit
print(b)     # Output: 10
