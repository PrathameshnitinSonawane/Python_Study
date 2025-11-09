#closures
def f1():
    x=10
    def f2():
        print(x)
    return f2
print(f1())


#2
def chaicoder(num):
    global x
    x=3
    def actual(x):
        return x**num
    return actual

square=chaicoder(2)
print(square)
cube=chaicoder(3)
print(cube)
print(square(5))
print(cube(4))