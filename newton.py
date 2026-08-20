# Exercise: Implement univariate Newton’s method as a Python function

def newton_optimize(x_0, fun):
    '''Newton’s method for optimzation'''
    tmp = 0
    def newton(x):
        '''apply for one-time newton'''  
        def f(x):
            '''refine the input function'''
            return eval(fun, {'x': x})
        def f1(x, ep=0.000001):
            '''calculate the first derivatives using a basic finite difference approach'''
            result = (f(x+ep) - f(x)) / ep
            return result
        def f2(x, ep=0.000001):
            '''calculate the second derivatives using a basic finite difference approach'''
            result = (f1(x+ep) - f1(x)) / ep
            return result 
        x_1 = x - f1(x)/f2(x)
        return x_1
    previous_newton = newton(x_0)

    for i in range(100):
        tmp = newton(previous_newton) #new x_1
        if tmp == previous_newton:
            break
        
        else:
            previous_newton = tmp

    return tmp


#import newton
#import numpy as np
#newton.optimize(start, fun)   ## Assuming your function is called `optimize`.
#newton.optimize(2.5, np.cos)  ## Minimizing cos(x) from close-ish to one minimum.