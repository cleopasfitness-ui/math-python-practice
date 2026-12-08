"""Solve a1*x + b1*y = c1 and a2*x + b2*y = c2 with Cramer's rule."""


def cramer_2x2(a1, b1, c1, a2, b2, c2):
    d = a1 * b2 - b1 * a2
    if d == 0:
        return None  # no unique solution
    return (c1 * b2 - b1 * c2) / d, (a1 * c2 - c1 * a2) / d


if __name__ == "__main__":
    # 6x + 5y = 38, 2x + 3y = 18 -> (3, 4)
    result = cramer_2x2(6, 5, 38, 2, 3, 18)
    print(result if result else "no unique solution")
