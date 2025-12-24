import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi


def f(x):
    return x**2


a = 0
b = 2


def monte_carlo_integral(func, a, b, n_samples=100000):
    x_test = np.linspace(a, b, 1000)
    max_value = max(func(x_test))

    x_random = np.random.uniform(a, b, n_samples)
    y_random = np.random.uniform(0, max_value, n_samples)

    points_under_curve = np.sum(y_random <= func(x_random))

    rectangle_area = (b - a) * max_value
    integral_value = (points_under_curve / n_samples) * rectangle_area

    return integral_value


n_samples = 100000
monte_carlo_result = monte_carlo_integral(f, a, b, n_samples)
analytical_result, error = spi.quad(f, a, b)

result_text = f"""{"=" * 60}
ОБЧИСЛЕННЯ ВИЗНАЧЕНОГО ІНТЕГРАЛА
{"=" * 60}

Функція: f(x) = x^2
Межі інтегрування: від {a} до {b}

Результат методу Монте-Карло ({n_samples:,} зразків):
  Інтеграл ≈ {monte_carlo_result:.10f}

Результат scipy.quad (аналітичний):
  Інтеграл = {analytical_result:.10f}
  Оцінка помилки = {error:.2e}

Аналітичне обчислення:
  ∫(x^2)dx від {a} до {b} = [x^3/3] від {a} до {b}
  = {b**3/3} - {a**3/3} = {b**3/3:.10f}

Порівняння результатів:
  Різниця: {abs(monte_carlo_result - analytical_result):.10f}
  Відносна помилка: {abs(monte_carlo_result - analytical_result) / analytical_result * 100:.6f}%
{"=" * 60}"""

print(result_text)

x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(x, y, "r", linewidth=2, label="f(x) = x²")

ix = np.linspace(a, b, 100)
iy = f(ix)
ax.fill_between(
    ix,
    iy,
    color="gray",
    alpha=0.3,
    label=f"Площа інтегрування ≈ {monte_carlo_result:.4f}",
)

ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.1])
ax.set_xlabel("x", fontsize=12)
ax.set_ylabel("f(x)", fontsize=12)

ax.axvline(
    x=a, color="gray", linestyle="--", linewidth=1.5, label=f"Нижня межа: x = {a}"
)
ax.axvline(
    x=b, color="gray", linestyle="--", linewidth=1.5, label=f"Верхня межа: x = {b}"
)

ax.set_title(
    f"Графік інтегрування f(x) = x² від {a} до {b}\n"
    f"Монте-Карло: {monte_carlo_result:.6f} | Аналітично: {analytical_result:.6f}",
    fontsize=14,
    fontweight="bold",
)
ax.legend(loc="upper left", fontsize=10)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("integration_plot.png", dpi=300, bbox_inches="tight")
print(f"\nГрафік збережено у файл: integration_plot.png")
plt.show()
