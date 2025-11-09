tea_variety=["balck","green","herbal","oolong","white","pu-erh"]
# print(tea_variety[0])  # Output: balck
# print(tea_variety[-1  ])  # Output: pu-erh
# print(tea_variety[1:4])  # Output: ['green', 'herbal', 'oolong']
# print(tea_variety[:3])  # Output: ['balck', 'green', 'herbal']
# print(tea_variety[2:])  # Output: ['herbal', 'oolong', 'white', 'pu-erh']
# print(tea_variety[-3:])  # Output: ['oolong', 'white', 'pu-erh']
# print(tea_variety[:-2])  # Output: ['balck', 'green', 'herbal', 'oolong']
# print(tea_variety[::2])  # Output: ['balck', 'herbal', 'white']
# print(tea_variety[::-1])  # Output: ['pu-erh', 'white', 'oolong', 'herbal', 'green', 'balck']
# tea_variety[0]="brown"
# print(tea_variety)  # Output: ['brown', 'green', 'herbal', 'oolong', 'white', 'pu-erh']
# tea_variety.append("yellow")
# print(tea_variety)  # Output: ['brown', 'green', 'herbal
# tea_variety[1:2]=["blue"]
# print(tea_variety)  # Output: ['brown', 'blue', 'herbal', 'oolong', 'white', 'pu-erh', 'yellow']
# tea_variety[1:1]=[] #this removes "blue"
# print(tea_variety)  # Output: ['brown', 'herbal', 'oolong', 'white', 'pu-erh', 'yellow']
# for tea in tea_variety:
#     print(tea)

# for tea in tea_variety:  #print all tea varieties in a single line separated by hyphens
#     print(tea,end="-")

# if "black" in tea_variety:
#     print("i have the black tea")

tea_variety.pop()  #removes the last item
print(tea_variety)  # Output: ['brown', 'herbal', 'oolong', 'white', 'pu-erh']
tea_variety.remove("green")  #removes the specified item
print(tea_variety)  # Output: ['brown', 'herbal', 'oolong', 'white', 'pu-erh']

tea_variety.insert(1,"red")  #inserts "red" at index 1
print(tea_variety)  # Output: ['brown', 'red', 'herbal', 'oolong', 'white', 'pu-erh']

tea_varietyCopy=tea_variety.copy()  #creates a copy of the list(diff references in diff memory locations)
print(tea_varietyCopy)  # Output: ['brown', 'red', 'herbal', 'oolong', 'white', 'pu-erh']
print(tea_varietyCopy)

#list comprehension
squared_numbers=[x**2 for x in range(0,6)]
print(squared_numbers)  # Output: [0, 1, 4, 9, 16, 25]