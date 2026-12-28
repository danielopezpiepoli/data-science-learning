from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats

ASSETS_DIR = Path(__file__).resolve().parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "font.sans-serif": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
})


def plot_asociacion_cualitativa() -> None:
    tabla = np.array([[60, 40], [80, 20]])
    pct_fila = tabla / tabla.sum(axis=1, keepdims=True) * 100
    filas = ["Básico", "Pro"]
    cols = ["Activo", "Churn"]

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    configs = [
        (tabla, "Frecuencias Observadas (Conteos)", "Blues", "{:.0f}"),
        (pct_fila, "Porcentajes por Fila (% Condicional)", "Oranges", "{:.1f}%"),
    ]

    for ax, (matriz, titulo, cmap, fmt) in zip(axes, configs):
        ax.imshow(matriz, cmap=cmap, aspect="auto")
        ax.set_xticks([0, 1])
        ax.set_yticks([0, 1])
        ax.set_xticklabels(cols)
        ax.set_yticklabels(filas)
        ax.set_title(titulo, fontweight="bold")
        ax.grid(False)

        vmax = matriz.max()
        for i in range(2):
            for j in range(2):
                val = matriz[i, j]
                color_txt = "white" if val > vmax * 0.65 else "#111827"
                ax.text(j, i, fmt.format(val), ha="center", va="center",
                        fontsize=13, fontweight="bold", color=color_txt)

    fig.suptitle("Cualitativa vs. Cualitativa: Plan vs. Churn (V de Cramér = 0.218)",
                 fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "asociacion_cualitativa.png", bbox_inches="tight")
    plt.close(fig)


def plot_correlacion_cuantitativa() -> None:
    rng = np.random.default_rng(42)
    x1 = np.linspace(0, 10, 120)
    y1 = 2.0 * x1 + rng.normal(0, 2.0, size=120)

    x2 = np.linspace(0.5, 10, 120)
    y2 = np.exp(0.55 * x2) + rng.normal(0, 5.0, size=120)

    x3 = np.linspace(-5, 5, 120)
    y3 = x3 ** 2 + rng.normal(0, 1.5, size=120)

    casos = [
        (x1, y1, "Lineal (Pearson ideal)"),
        (x2, y2, "Monótona no lineal (Spearman ideal)"),
        (x3, y3, "No monótona (cuadrática)"),
    ]

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.3))
    for ax, (x, y, titulo) in zip(axes, casos):
        r, _ = stats.pearsonr(x, y)
        rho, _ = stats.spearmanr(x, y)
        tau, _ = stats.kendalltau(x, y)

        ax.scatter(x, y, color="#2563eb", alpha=0.65, s=22, edgecolor="white", linewidth=0.4)
        ax.set_title(f"{titulo}\nr={r:.2f} | ρ={rho:.2f} | τ={tau:.2f}",
                     fontsize=10, fontweight="bold")
        ax.set_xlabel("X")
        ax.set_ylabel("Y")

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "correlacion_cuantitativa.png", bbox_inches="tight")
    plt.close(fig)


def plot_asociacion_mixta_eta() -> None:
    rng = np.random.default_rng(42)
    # Caso 1: Alto Eta^2 (grupos bien separados)
    alto_jr = rng.normal(2000, 250, size=200)
    alto_sr = rng.normal(4000, 250, size=200)
    # Caso 2: Bajo Eta^2 (grupos casi solapados)
    bajo_jr = rng.normal(2900, 500, size=200)
    bajo_sr = rng.normal(3100, 500, size=200)

    def eta2(a: np.ndarray, b: np.ndarray) -> float:
        todos = np.concatenate([a, b])
        m = todos.mean()
        sst = ((todos - m) ** 2).sum()
        ssb = len(a) * (a.mean() - m) ** 2 + len(b) * (b.mean() - m) ** 2
        return float(ssb / sst)

    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.4))

    # Panel 1: Boxplots agrupados (alto eta^2)
    bp = axes[0].boxplot([alto_jr, alto_sr], tick_labels=["Junior", "Senior"],
                     patch_artist=True, 
                     widths=0.5)
    for patch, color in zip(bp["boxes"], ["#3b82f6", "#16a34a"]):
        patch.set_facecolor(color)
        patch.set_alpha(0.6)
    axes[0].set_title(f"Separación Alta (η² = {eta2(alto_jr, alto_sr):.2f})\nBoxplots agrupados",
                      fontweight="bold")
    axes[0].set_ylabel("Salario mensual")

    # Panel 2: Densidades superpuestas (bajo eta^2)
    x_grid = np.linspace(1200, 4800, 300)
    for arr, label, color in [(bajo_jr, "Junior", "#3b82f6"), (bajo_sr, "Senior", "#dc2626")]:
        kde = stats.gaussian_kde(arr)
        axes[1].plot(x_grid, kde(x_grid), color=color, linewidth=2, label=label)
        axes[1].fill_between(x_grid, kde(x_grid), color=color, alpha=0.2)
    axes[1].set_title(f"Separación Baja (η² = {eta2(bajo_jr, bajo_sr):.2f})\nDensidades superpuestas",
                      fontweight="bold")
    axes[1].set_xlabel("Salario mensual")
    axes[1].set_ylabel("Densidad")
    axes[1].legend()

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "asociacion_mixta_eta.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    plot_asociacion_cualitativa()
    plot_correlacion_cuantitativa()
    plot_asociacion_mixta_eta()
    print(f"Gráficas generadas correctamente en: {ASSETS_DIR}")
