"""Federated averaging (FedAvg) in its smallest form: three organizations train one linear model
together without sending their data anywhere.

True relation: y = 2*x1 - 3*x2 + 1 (+ noise). Each organization only sees part of the picture:
  A: x2 is almost constant, so A alone cannot learn the effect of x2
  B: x1 is almost constant, so B alone cannot learn the effect of x1
  C: few samples of both
Run:  python fedavg_demo.py
"""
import numpy as np

rng = np.random.default_rng(7)
TRUE_W = np.array([2.0, -3.0, 1.0])                     # w1, w2, bias


def make_data(n, x1_spread, x2_spread):
    x = np.column_stack([rng.normal(0, x1_spread, n), rng.normal(0, x2_spread, n), np.ones(n)])
    return x, x @ TRUE_W + rng.normal(0, 0.3, n)


clients = {"A": make_data(200, 1.0, 0.05), "B": make_data(200, 0.05, 1.0), "C": make_data(30, 1.0, 1.0)}
x_test, y_test = make_data(2000, 1.0, 1.0)


def train(w, x, y, epochs, lr=0.05):
    """Plain gradient descent on mean squared error, starting from the weights w."""
    w = w.copy()
    for _ in range(epochs):
        w -= lr * 2 * x.T @ (x @ w - y) / len(y)
    return w


def mse(w):
    return float(np.mean((x_test @ w - y_test) ** 2))


print("1) each organization trains alone")
for name, (x, y) in clients.items():
    w = train(np.zeros(3), x, y, epochs=300)
    print(f"   {name}: weights {np.round(w, 2)}  test error {mse(w):.3f}")

print("2) federated averaging: only weights travel, never the rows")
w_global = np.zeros(3)
total = sum(len(y) for _, y in clients.values())
for rnd in range(1, 31):
    local = {name: train(w_global, x, y, epochs=5) for name, (x, y) in clients.items()}   # on site
    w_global = sum(len(clients[n][1]) / total * w for n, w in local.items())              # server averages
    if rnd in (1, 5, 10, 30):
        print(f"   round {rnd:2}: weights {np.round(w_global, 2)}  test error {mse(w_global):.3f}")

print("3) for comparison: all data pooled in one place (what federated learning avoids)")
x_all = np.vstack([x for x, _ in clients.values()])
y_all = np.concatenate([y for _, y in clients.values()])
w = train(np.zeros(3), x_all, y_all, epochs=300)
print(f"   pooled: weights {np.round(w, 2)}  test error {mse(w):.3f}   (noise floor is 0.09)")
