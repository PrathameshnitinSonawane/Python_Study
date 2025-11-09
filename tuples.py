tea_types=("chai","black","green","oolong","white","herbal")
print(tea_types)
print(tea_types[-1])
print(tea_types[2:5]   )
print(len(tea_types))
for tea in tea_types:
    print("ilike to drink"+tea+"tea")

#supports all list operations except the mutaion(it is immutable)
more_tea=( "chai","matcha")  # we can add the teas like this
all_teas=tea_types+more_tea
print(all_teas)    

more_tea.count("chai")  # counts how many times chai is there
print(more_tea.count("chai"))
print(all_teas.index("green"))  # gives the index of green

type(tea_types)  # shows the type of the variable
print(type(tea_types))