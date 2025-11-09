# numbers=[1,2,-2,3,5,-6,8,9,-5]
# positive_number_count=0
# for num in numbers:
#     if num>0:
#         positive_number_count+=1
# print("total number of positive number is :",positive_number_count)  

#code for sum of even numbers in a list
# num=10
# sum_even=0
# for i in range(0,num+1):
#     if i%2==0:
#         sum_even+=1

# print("sum of even numbers is:",sum_even) 
 
#code for print the multiplication table for upto 10,but skip the 5th iteration
# num=3
# for i in range(1,11):
#     if i==5:    #skiping the 5ht iteration
#         continue
#     print(num,"x",i,"=",num*i)         


#reversing the string using loop
# input_str=str(input("enter the string:"))
# reversed_str=""
# for i in input_str:
#     reversed_str=i+reversed_str
# print("reversed string is:",reversed_str)

#finding the repeated characters in a string
#intput_str=str(input("enter the string:"))
# for char in input_str:
#     if input_str.count(char)>1:
#         print("the repeated character is:",char)
#         break

#fatorial of a number using loop
# number=5
# factorial=1
# while number>0:
#     factorial=factorial*number
#     number=number-1
# print("factorial is:",factorial)        


#validate the input until the user enter the value between 1 to 10
# user_input=int(input("enter a number between 1 to 10:"))
# while True:
#     if 1<=user_input<=10:
#         print("thank you!")
#         break
#     else:
#         user_input=int(input("invalid input,please enter a number between 1 to 10:"))


#prime number checker

# num=int(input("enter a number:"))
# is_prime=True
# if num<=1:
#     is_prime=False
# else:
#     for i in range(2,num):
#         if num%i==0:
#             is_prime=False
#             break
            
# if is_prime:
#     print(num,"is a prime number")
# else:
#     print(num,"is not a prime number")


#uniqness in the list and print duplicate elements
# lst=["apple","banana","orange","apple","kiwi","banana" ]
# unique_elements=set()
# for item in lst:
#     if item in unique_elements:
#         print("duplicate found",item)
#         break    
#     unique_elements.add(item)
 

 #exponential backoff
import time
wait_time=1
max_retries=5
attempts =0
while attempts<max_retries:
    print("attempts",attempts+1,"wait_time:",wait_time,"seconds")
    time.sleep(wait_time)
    wait_time=wait_time*2
    attempts=attempts+1
print("max retries reached,operation failed")
