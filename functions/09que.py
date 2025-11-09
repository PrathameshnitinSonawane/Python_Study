#write the generator function that yeild the even numbers at the given range
def even_generator(n):
    for i in range(2,n+1,2):
        yield i                #this is very similar to return but it returns a generator object and stores the pointer in  the same location in the memory
for num in even_generator(20):
    print(num)        