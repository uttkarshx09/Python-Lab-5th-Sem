x = 5  

def function():
    y = 10 
    k = x + 1 
    x = x + 1
    print("Inside the function:")
    print("x =", k) 
    print("y =", y) 

function()

print("Outside the function:")
print("x =", x)  
# print("y =", y)  