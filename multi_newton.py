# Multivariate Newton’s method

def deriv(f, x, eps = 1e-5):
    return (f(x+eps) - f(x)) / eps


def deriv2(f, x, eps = 1e-5):
    return (deriv(f, x+eps, eps) - deriv(f, x, eps)) / eps


def optimize(x0, f, tol =1e-4):
    x_new = x0 - deriv(f, x0)/ deriv2(f, x0)
    x = x0
    while abs(x_new - x) > tol:
        x = x_new
        x_new = x0 - deriv(f, x) / deriv2(f, x)
    return {"x": x_new,
            'value': f(x_new)}



# def f(x):
#    return x**2+y**2

import scipy
import numpy as np
import sympy as sp
# np.linalg.solve




# Define symbolic variables
x, y = sp.symbols('x y')

# Define the vector of equations
F = sp.Matrix([x**2 + y, 3*x + y**3])

# Define the variables to differentiate against
X = sp.Matrix([x, y])

# Compute the symbolic Jacobian matrix
jacobian_matrix = F.jacobian(X) 
print("Symbolic Jacobian:")
print(jacobian_matrix)

# Evaluate the Jacobian at a specific numerical point (e.g., x=2, y=3)
numerical_val = jacobian_matrix.subs({x: 2, y: 3})
print("\nEvaluated at (2,3):")
print(numerical_val)


#def m_optimize(x0, y0, tol=1e-4):
    