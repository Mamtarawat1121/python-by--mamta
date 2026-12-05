import numpy as np
import matplotlib.pyplot as plt

def display_curves():
    x = np.linspace(-5, 5, 100)

    y1 = np.sin(x)
    y2 = np.cos(x)
    y3 = x**2
    y4 = np.exp(x)

    plt.plot(x, y1, label="Sine Curve")
    plt.plot(x, y2, label="Cosine Curve")
    plt.plot(x, y3, label="Polynomial Curve")
    plt.plot(x, y4, label="Exponential Curve")

    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.title("Different Mathematical Curves")
    plt.legend()
    plt.grid()
    plt.show()

display_curves()