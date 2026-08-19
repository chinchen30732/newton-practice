# Exercise: Implement univariate Newton’s method as a Python function

def newton(x):
    def f0(x):
        f= x^2-4*x+6
        return f
    
    def f1(x):
        f= 2*x-4
        return f
    
    def f2(x):
        f=2
        return f
        
    x_1 = x - f1(x)/f2(x)
    return x_1


x_0 = int(input("plz input a starting value):"))
tmp = 0
previous_newton = newton(x_0)

for i in range(100):
    tmp = newton(previous_newton) #new x_1
    if tmp == previous_newton:
        break
        
    else:
        previous_newton = tmp

print(tmp)



#import newton
#import numpy as np
#newton.optimize(start, fun)   ## Assuming your function is called `optimize`.
#newton.optimize(2.5, np.cos)  ## Minimizing cos(x) from close-ish to one minimum.