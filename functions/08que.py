#function with kargs
def print_kwargs(**kwargs): #kwargs is a dictionary there is no limit on the number of key value pairs
    for key,value in kwargs.items():
        print(f"{key}:{value}")

print_kwargs(name="ram",age=25,city="delhi")        