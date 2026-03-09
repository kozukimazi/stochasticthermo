import numpy as np
import matplotlib.pyplot as plt

#this code correspond to 1D brownian motion

print("hello world")
print("welcome to my project")

x = np.linspace(0, 10, 100)
y = np.sin(x)
plt.plot(x, y)
plt.title("Sine Wave")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.grid()
plt.savefig("sine_wave.pdf")