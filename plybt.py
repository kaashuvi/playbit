#Activity 1

def swap1(a, b):
    a= a ^ b
    b= a ^ b
    a= a ^ b
    print("After swapping 1 : a = ", a, "b  = ", b)
def swap2(a, b):
    a= (a & b) + (a | b)
    b= a + (~b) + 1
    a= b + (~a) + 1
    print("After swapping 2 : a = ", a, "b  = ", b)
a = int(input("Enter value of a:"))
b = int(input("Enter value of b:"))
print("Before swapping 2 : a = ", a, "b  = ", b)
swap1(a, b)
swap2(a, b)


    