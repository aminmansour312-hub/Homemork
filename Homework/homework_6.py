import numpy as np


def f(x): return np.sin(x)

def df(x,h): return (f(x+h)- f(x)) / h

h = 1e-9
x = float(input())


print(df(x,h))