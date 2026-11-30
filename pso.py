import random

XMIN, XMAX = -5.0, 5.0
VMAX = 10.0
C1 = 0.8
C2 = 2.0
C3 = 2.0


def f(x):
    return -x ** 2 + 4 * x


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def init(n, x_init=None):
    if x_init is None:
        x = [random.uniform(XMIN, XMAX) for _ in range(n)]
        v = [random.uniform(-VMAX, VMAX) for _ in range(n)]
    else:
        x = list(x_init)
        v = [0.0] * len(x)
    pbest = x[:]
    gbest = max(pbest, key=f)
    return x, v, pbest, gbest


def pso(n=20, tmax=100, x_init=None, verbose=False):
    x, v, pbest, gbest = init(n, x_init)
    n = len(x)
    for t in range(1, tmax + 1):
        for i in range(n):
            r1, r2 = random.random(), random.random()
            v[i] = C1 * v[i] + C2 * r1 * (pbest[i] - x[i]) + C3 * r2 * (gbest - x[i])
            v[i] = clamp(v[i], -VMAX, VMAX)
            x[i] = clamp(x[i] + v[i], XMIN, XMAX)
            if f(x[i]) > f(pbest[i]):
                pbest[i] = x[i]
            if f(x[i]) > f(gbest):
                gbest = x[i]
        if verbose:
            print(f"Iter {t:3d} | x = {[round(a, 3) for a in x]} | gbest = {gbest:.4f} | f(gbest) = {f(gbest):.4f}")
    return gbest, f(gbest)


if __name__ == "__main__":
    x, v, pbest, gbest = init(3, x_init=[2, 4, -1])
    print("pbest initiaux :", pbest, "| gbest :", gbest)
    pso(tmax=1, x_init=[2, 4, -1], verbose=True)
    best_x, best_f = pso(n=20, tmax=100)
    print(f"x = {best_x:.5f}, f(x) = {best_f:.5f}")