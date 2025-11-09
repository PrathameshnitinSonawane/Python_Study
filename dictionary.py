chai_types={"abc":"123","cde":"456","efg":"789"}
#print(chai_types)
print(chai_types["abc"])
print(chai_types.get("cde"))

chai_types["efg"]="786"
print(chai_types)

for chai in chai_types:
    print(chai)

for chai in chai_types:
    print(chai,chai_types[chai])    #gies both key and value

for key , value in chai_types.items():
    print(key,value)

chai_types.pop("abc")    
print(chai_types)

chai_types.popitem() #pops the last item
print(chai_types)   

del chai_types["cde"]  #deletes specific item (from the memory)
print(chai_types)

#dictionary comprehension
squared_num={x:x**2 for x in range(6)}
print(squared_num)  # Output: {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
squared_num.clear()
print(squared_num)  # Output: {}

keys=["masala","ginger","lemon"]
default_value="tasty"
new_dict=dict.fromkeys(keys,default_value)
print(new_dict)


new_dict1=dict.fromkeys(keys,keys)
print(new_dict1) # Output: {'masala': 'masala', 'ginger': 'ginger', 'lemon': 'lemon'}   