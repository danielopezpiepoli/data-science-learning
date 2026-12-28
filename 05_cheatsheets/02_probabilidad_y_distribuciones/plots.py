from pathlib import Path
import numpy as np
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

def plot_discretas() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

    # 1. Binomial
    k_bin = np.arange(0, 21)
    for p, color in [(0.2, "#2563eb"), (0.5, "#16a34a"), (0.8, "#dc2626")]:
        pmf = stats.binom.pmf(k_bin, n=20, p=p)
        axes[0].plot(k_bin, pmf, "o-", label=f"n=20, p={p}", color=color, linewidth=1.8)
    axes[0].set_title("Distribución Binomial (PMF)", fontweight="bold")
    axes[0].set_xlabel("Número de éxitos (k)")
    axes[0].set_ylabel("P(X = k)")
    axes[0].legend()

    # 2. Poisson
    k_pois = np.arange(0, 21)
    for lam, color in [(1.5, "#2563eb"), (5.0, "#16a34a"), (10.0, "#dc2626")]:
        pmf = stats.poisson.pmf(k_pois, mu=lam)
        axes[1].plot(k_pois, pmf, "s-", label=f"λ = {lam}", color=color, linewidth=1.8)
    axes[1].set_title("Distribución de Poisson (PMF)", fontweight="bold")
    axes[1].set_xlabel("Número de eventos en intervalo (k)")
    axes[1].set_ylabel("P(X = k)")
    axes[1].legend()

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "distribuciones_discretas.png", bbox_inches="tight")
    plt.close(fig)


def plot_continuas() -> None:
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))

    # 1. Uniforme Continua
    x_unif = np.linspace(-2, 12, 400)
    axes[0].plot(x_unif, stats.uniform.pdf(x_unif, loc=0, scale=10), color="#2563eb", linewidth=2, label="U(0, 10)")
    axes[0].fill_between(x_unif, stats.uniform.pdf(x_unif, loc=0, scale=10), color="#2563eb", alpha=0.15)
    axes[0].set_title("Distribución Uniforme (PDF)", fontweight="bold")
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("Densidad f(x)")
    axes[0].set_ylim(0, 0.14)
    axes[0].legend()

    # 2. Normal
    x_norm = np.linspace(-8, 12, 400)
    params_norm = [
        (0, 1, "μ=0, σ=1 (Estándar)", "#2563eb"),
        (0, 2, "μ=0, σ=2 (Mayor dispersión)", "#dc2626"),
        (3, 1, "μ=3, σ=1 (Desplazada)", "#16a34a"),
    ]
    for mu, sigma, label, color in params_norm:
        axes[1].plot(x_norm, stats.norm.pdf(x_norm, mu, sigma), label=label, color=color, linewidth=2)
    axes[1].set_title("Distribución Normal (PDF)", fontweight="bold")
    axes[1].set_xlabel("x")
    axes[1].legend(fontsize=8)

    # 3. Exponencial
    x_exp = np.linspace(0, 5, 400)
    for lam, color in [(0.5, "#2563eb"), (1.0, "#16a34a"), (2.5, "#dc2626")]:
        axes[2].plot(
            x_exp,
            stats.expon.pdf(x_exp, scale=1 / lam),
            label=f"λ={lam} (E[X]={1/lam:.2f})",
            color=color,
            linewidth=2,
        )
    axes[2].set_title("Distribución Exponencial (PDF)", fontweight="bold")
    axes[2].set_xlabel("Tiempo de espera (x)")
    axes[2].legend(fontsize=8)

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "distribuciones_continuas.png", bbox_inches="tight")
    plt.close(fig)



def plot_muestrales() -> None:
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.2))

    # 1. t-Student vs Normal
    x_t = np.linspace(-4.5, 4.5, 400)
    axes[0].plot(x_t, stats.norm.pdf(x_t), "k--", label="Normal N(0,1)", linewidth=2)
    for df, color in [(1, "#dc2626"), (5, "#f59e0b"), (30, "#2563eb")]:
        axes[0].plot(x_t, stats.t.pdf(x_t, df=df), label=f"t-Student (ν={df})", color=color, linewidth=1.8)
    axes[0].set_title("t-Student vs. Normal", fontweight="bold")
    axes[0].set_xlabel("Estadístico t")
    axes[0].set_ylabel("Densidad")
    axes[0].legend(fontsize=8)

    # 2. Chi-cuadrado
    x_chi = np.linspace(0.01, 25, 400)
    for df, color in [(2, "#dc2626"), (5, "#16a34a"), (10, "#2563eb")]:
        axes[1].plot(x_chi, stats.chi2.pdf(x_chi, df=df), label=f"χ² (ν={df})", color=color, linewidth=1.8)
    axes[1].set_title("Distribución Chi-cuadrado (χ²)", fontweight="bold")
    axes[1].set_xlabel("x")
    axes[1].set_ylim(0, 0.35)
    axes[1].legend(fontsize=8)

    # 3. F de Snedecor
    x_f = np.linspace(0.01, 5, 400)
    for (d1, d2), color in [((2, 10), "#dc2626"), ((5, 20), "#16a34a"), ((15, 30), "#2563eb")]:
        axes[2].plot(x_f, stats.f.pdf(x_f, dfn=d1, dfd=d2), label=f"F({d1}, {d2})", color=color, linewidth=1.8)
    axes[2].set_title("Distribución F de Snedecor", fontweight="bold")
    axes[2].set_xlabel("Estadístico F")
    axes[2].legend(fontsize=8)

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "distribuciones_muestrales.png", bbox_inches="tight")
    plt.close(fig)


def plot_tcl() -> None:
    rng = np.random.default_rng(42)
    poblacion = rng.exponential(scale=1.0, size=200_000)

    fig, axes = plt.subplots(1, 4, figsize=(15, 3.8))
    tamanos = [1, 5, 30, 100]
    titulos = [
        "Población Original (n=1)\nExponencial (Asimétrica)",
        "Medias Muestrales (n=5)\nEmpieza a centrarse",
        "Medias Muestrales (n=30)\nCampana Normal",
        "Medias Muestrales (n=100)\nAlta precisión (SE = σ/√n)",
    ]

    for ax, n, titulo in zip(axes, tamanos, titulos):
        if n == 1:
            muestras = poblacion[:10_000]
            ax.hist(muestras, bins=40, range=(0, 5), density=True, color="#3b82f6", alpha=0.65, edgecolor="white")
        else:
            muestras = rng.choice(poblacion, size=(10_000, n)).mean(axis=1)
            ax.hist(muestras, bins=40, range=(0, 2.5), density=True, color="#3b82f6", alpha=0.65, edgecolor="white")

            mu = 1.0
            se = 1.0 / np.sqrt(n)
            x_grid = np.linspace(0, 2.5, 300)
            ax.plot(x_grid, stats.norm.pdf(x_grid, mu, se), "r-", linewidth=2, label="Normal teórica")
            ax.set_xlim(0, 2.5)
            ax.legend(fontsize=8)

        ax.set_title(titulo, fontsize=9.5, fontweight="bold")
        ax.set_xlabel("Valor / Media muestral")

    axes[0].set_ylabel("Densidad")
    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "teorema_central_limite.png", bbox_inches="tight")
    plt.close(fig)



if __name__ == "__main__":
    plot_discretas()
    plot_continuas()
    plot_muestrales()
    plot_tcl()
    print(f"Gráficas generadas correctamente en: {ASSETS_DIR}")

