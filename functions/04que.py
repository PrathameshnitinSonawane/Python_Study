#function returning multiple values
import math
def circle(radius):
    return 2 * math.pi*radius,math.pi*radius*radius

circumference,area=circle(5)
print("Circumference:",round(circumference,2),"area=",round(area,3))