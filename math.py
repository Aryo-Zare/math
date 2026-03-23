

# %%

# fun

# \int_{0}^{\infty}{x^2e^{-x}}\thinsp\ dx=2

# %%

import numpy as np
import matplotlib.pyplot as plt

# %%


# Define the function
def f(x):
    return x**2 * np.exp(-x)

# Range for plotting
x = np.linspace(-5, 20, 500)
y = f(x)

# Plot
plt.figure(figsize=(8,5))
plt.plot(x, y, label=r"$f(x) = x^2 e^{-x}$", color="blue")
plt.axhline(0, color='black', linewidth=0.7)
plt.title("Plot of $x^2 e^{-x}$ for x ∈ [-5, 20]")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.legend()
plt.show()

# %%

plt.savefig( r'F:\OneDrive - Uniklinik RWTH Aachen\miscellansous\math\exp_6.svg' )
plt.savefig( r'F:\OneDrive - Uniklinik RWTH Aachen\miscellansous\math\exp_6.pdf' )

# %%

# chatGPT : "If you'd like, I can also compute the integral numerically in Python to verify that it equals 2."

# %%

