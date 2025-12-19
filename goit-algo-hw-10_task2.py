import random
import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi

def f(x):
    return x ** 2

a = 0
b = 2

def monte_carlo_integral(func, a, b, n=100000):
    x_random = [random.uniform(a, b) for _ in range(n)]
    y_values = [func(x) for x in x_random]
    return (b - a) * sum(y_values) / n


mc_result = monte_carlo_integral(f, a, b)

quad_result, error = spi.quad(f, a, b)

print("Метод Монте-Карло:", mc_result)
print("Метод quad:", quad_result)
print("Різниця:", abs(mc_result - quad_result))

x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()
ax.plot(x, y, 'r', linewidth=2)

ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)

ax.set_xlabel("x")
ax.set_ylabel("f(x)")
ax.set_title("Інтегрування f(x) = x² від 0 до 2")
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
plt.grid()
plt.show()
