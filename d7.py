import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import root
def f(x):
    return (x-6)**2 +10

def y(x):
    return (x-2)**2+15
sol2=root(y,x0=0.0)
sol=root(f,x0=0.0)
print("result",sol.x)
print("result2",sol2.x)
x_value=np.linspace(0,10,50)
y_value=f(x_value)
plt.plot(x_value,y_value)
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.show()