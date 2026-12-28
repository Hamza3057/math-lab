import matplotlib.pyplot as plt
import numpy as np

MENU = {
    "a": (lambda x: x**2, "fonction x²", -10, 10),
    "b": (lambda x: x**3, "fonction x³", -10, 10),
    "c": (np.sin, "fonction sin(x)", -10, 10),
    "d": (np.cos, "fonction cos(x)", -10, 10),
    "e": (np.exp, "fonction exp(x)", -10, 10),
    "f": (np.log, "fonction ln(x)", 0.1, 10),
    "g": (lambda x: 1 / x, "fonction 1/x", 0.1, 10),
    "h": (np.tan, "fonction tan(x)", 0.1, 10),
    "i": (np.sqrt, "fonction racine²", 0.1, 10),
}


def demander_choix() -> str:
    while True:
        for cle, infos in MENU.items():
            print(f"{cle} = {infos[1]}")
        choice = input(": ").strip().lower()
        if choice in MENU:
            return choice
        print("Entrée invalide. Choisissez uniquement une lettre du menu.\n")


def tracer(x, y, titre):
    plt.plot(x, y, label="f(x)")
    plt.plot(x, np.gradient(y, x), "--", label="f'(x)")
    plt.legend()
    plt.title(titre)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.show()


choice = demander_choix()
fn, titre, xmin, xmax = MENU[choice]
x = np.linspace(xmin, xmax, 100)
y = fn(x)
tracer(x, y, titre)
