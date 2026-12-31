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


def plot_intervalos_confianza() -> None:
    rng = np.random.default_rng(42)
    mu_real = 50.0
    sigma = 10.0
    n = 30
    n_simulaciones = 20
    z_crit = stats.norm.ppf(0.975)

    fig, ax = plt.subplots(figsize=(9, 5.0))
    aciertos = 0

    for i in range(n_simulaciones):
        muestra = rng.normal(mu_real, sigma, size=n)
        media = muestra.mean()
        me = z_crit * (muestra.std(ddof=1) / np.sqrt(n))
        captura = (media - me <= mu_real <= media + me)
        if captura:
            aciertos += 1
        color = "#2563eb" if captura else "#dc2626"
        ax.errorbar(media, i + 1, xerr=me, fmt="o", color=color, ecolor=color,
                    capsize=3, markersize=4.5, linewidth=1.6)

    ax.axvline(mu_real, color="#111827", linestyle="--", linewidth=1.8, label=f"Media real μ = {mu_real:.0f}")
    ax.set_yticks(range(1, n_simulaciones + 1))
    ax.set_xlabel("Valor estimado e Intervalo de Confianza al 95%")
    ax.set_ylabel("Número de muestra simulada")
    ax.set_title(f"Simulación de {n_simulaciones} IC al 95% ({aciertos}/{n_simulaciones} capturan a μ)",
                 fontweight="bold")
    ax.legend(loc="upper right")

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "intervalos_confianza.png", bbox_inches="tight")
    plt.close(fig)


def plot_hipotesis_errores_potencia() -> None:
    x = np.linspace(-3.5, 6.5, 500)
    mu0, mu1, se = 0.0, 2.8, 1.0
    crit = stats.norm.ppf(0.95, loc=mu0, scale=se)

    fig, ax = plt.subplots(figsize=(10.0, 4.3))
    ax.plot(x, stats.norm.pdf(x, mu0, se), color="#2563eb", linewidth=2.2, label="H₀ cierta (sin efecto)")
    ax.plot(x, stats.norm.pdf(x, mu1, se), color="#16a34a", linewidth=2.2, label="H₁ cierta (efecto real)")

    x_alpha = x[x >= crit]
    x_beta = x[x <= crit]
    ax.fill_between(x_alpha, stats.norm.pdf(x_alpha, mu0, se), color="#dc2626", alpha=0.45,
                    label="Error Tipo I (α = 0.05)")
    ax.fill_between(x_beta, stats.norm.pdf(x_beta, mu1, se), color="#f59e0b", alpha=0.35,
                    label="Error Tipo II (β)")
    ax.fill_between(x_alpha, stats.norm.pdf(x_alpha, mu1, se), color="#16a34a", alpha=0.20,
                    label="Potencia (1 − β)")

    ax.axvline(crit, color="#111827", linestyle="--", linewidth=1.6, label=f"Valor crítico = {crit:.2f}")
    ax.set_title("Contraste de Hipótesis: α (Error Tipo I), β (Error Tipo II) y Potencia", fontweight="bold")
    ax.set_xlabel("Estadístico de prueba")
    ax.set_ylabel("Densidad")
    ax.legend(fontsize=8.5, loc="upper left")

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "hipotesis_errores_potencia.png", bbox_inches="tight")
    plt.close(fig)


def plot_ttest_welch() -> None:
    grupo_a = np.array([45, 48, 50, 47, 45])
    grupo_b = np.array([38, 40, 39, 41, 37])
    t_stat, p_val = stats.ttest_ind(grupo_a, grupo_b, equal_var=False)

    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    bp = ax.boxplot([grupo_a, grupo_b], tick_labels=["Grupo A\n(Checkout actual)", "Grupo B\n(Checkout nuevo)"],
                    patch_artist=True, widths=0.45)
    for patch, color in zip(bp["boxes"], ["#64748b", "#16a34a"]):
        patch.set_facecolor(color)
        patch.set_alpha(0.65)

    # Puntos crudos encima de los boxplots
    ax.scatter([1] * len(grupo_a), grupo_a, color="#1e293b", zorder=3, s=35)
    ax.scatter([2] * len(grupo_b), grupo_b, color="#14532d", zorder=3, s=35)

    ax.set_title(f"t-test de Welch: Checkout A vs. B (t = {t_stat:.2f} | p = {p_val:.4f})", fontweight="bold")
    ax.set_ylabel("Tiempo de compra (segundos)")

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "ttest_welch.png", bbox_inches="tight")
    plt.close(fig)


def plot_anova_un_factor() -> None:
    canal_a = np.array([19, 20, 21])
    canal_b = np.array([20, 21, 22])
    canal_c = np.array([29, 30, 31])
    f_stat, p_val = stats.f_oneway(canal_a, canal_b, canal_c)
    media_global = np.concatenate([canal_a, canal_b, canal_c]).mean()

    fig, ax = plt.subplots(figsize=(8.0, 4.2))
    bp = ax.boxplot([canal_a, canal_b, canal_c], tick_labels=["Canal A", "Canal B", "Canal C"],
                    patch_artist=True, widths=0.45)
    for patch, color in zip(bp["boxes"], ["#3b82f6", "#60a5fa", "#16a34a"]):
        patch.set_facecolor(color)
        patch.set_alpha(0.65)

    ax.axhline(media_global, color="#dc2626", linestyle="--", linewidth=1.6,
               label=f"Media global = {media_global:.2f} EUR")
    ax.set_title(f"ANOVA de un factor: Ticket medio por canal (F = {f_stat:.1f} | p = {p_val:.1e})",
                 fontweight="bold")
    ax.set_ylabel("Ticket medio (EUR)")
    ax.legend(loc="upper left")

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "anova_un_factor.png", bbox_inches="tight")
    plt.close(fig)


def plot_tukey_hsd() -> None:
    canal_a = np.array([19, 20, 21])
    canal_b = np.array([20, 21, 22])
    canal_c = np.array([29, 30, 31])

    res = stats.tukey_hsd(canal_a, canal_b, canal_c)
    ci = res.confidence_interval(confidence_level=0.95)

    pares = ["Canal A vs. B", "Canal A vs. C", "Canal B vs. C"]
    # Diferencias entre medias: (0-1), (0-2), (1-2)
    indices = [(0, 1), (0, 2), (1, 2)]

    fig, ax = plt.subplots(figsize=(8.0, 3.8))
    for y, (label, (i, j)) in enumerate(zip(pares, indices)):
        diff = res.statistic[i, j]
        low = ci.low[i, j]
        high = ci.high[i, j]
        p_val = res.pvalue[i, j]
        sig = p_val <= 0.05
        color = "#16a34a" if sig else "#64748b"

        ax.errorbar(
            diff, y,
            xerr=[[diff - low], [high - diff]],
            fmt="o", color=color, ecolor=color,
            capsize=5, markersize=7, linewidth=2.2,
        )
        etiqueta = f"Δ = {diff:.1f} EUR (p = {p_val:.3f})"
        ax.text(diff, y + 0.18, etiqueta, ha="center", va="bottom",
                fontsize=8.5, fontweight="bold", color=color)

    ax.axvline(0, color="#dc2626", linestyle="--", linewidth=1.6, label="Sin diferencia (Δ = 0)")
    ax.set_yticks(range(len(pares)))
    ax.set_yticklabels(pares)
    ax.set_ylim(-0.6, 2.7)
    ax.set_xlabel("Diferencia de medias e IC al 95% (EUR)")
    ax.set_title("Tukey HSD: Comparación por pares tras ANOVA", fontweight="bold")
    ax.legend(loc="lower left")

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "tukey_hsd.png", bbox_inches="tight")
    plt.close(fig)


def plot_chi_cuadrado() -> None:
    categorias = ["Básico\nActivo", "Básico\nChurn", "Pro\nActivo", "Pro\nChurn"]
    observados = [60, 40, 80, 20]
    esperados = [70, 30, 70, 30]

    x = np.arange(len(categorias))
    width = 0.36

    fig, ax = plt.subplots(figsize=(8.5, 4.3))
    rects1 = ax.bar(x - width / 2, observados, width, label="Observados (O)", color="#2563eb", alpha=0.85)
    rects2 = ax.bar(x + width / 2, esperados, width, label="Esperados bajo H₀ (E)", color="#94a3b8", alpha=0.85)

    ax.bar_label(rects1, padding=3, fontsize=9, fontweight="bold")
    ax.bar_label(rects2, padding=3, fontsize=9)
    ax.set_xticks(x)
    ax.set_xticklabels(categorias)
    ax.set_ylabel("Número de clientes")
    ax.set_title("Chi-cuadrado de Independencia: Observados vs. Esperados (χ² = 9.52 | p = 0.0020)",
                 fontweight="bold")
    ax.legend()

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "chi_cuadrado_independencia.png", bbox_inches="tight")
    plt.close(fig)


def plot_mann_whitney_u() -> None:
    grupo_a = np.array([10, 12, 14, 1000])
    grupo_b = np.array([20, 22, 24, 26])
    u_stat, p_val = stats.mannwhitneyu(grupo_a, grupo_b, alternative="two-sided")

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.2))

    # Panel 1: Escala completa (el outlier 1000 aplasta todo)
    axes[0].boxplot([grupo_a, grupo_b], tick_labels=["Grupo A", "Grupo B"], patch_artist=True, widths=0.45)
    axes[0].set_title("Escala cruda (con outlier = 1000)\nDistorsiona la media", fontweight="bold")
    axes[0].set_ylabel("Valor medido")

    # Panel 2: Rangos (lo que realmente compara Mann-Whitney U)
    todos = np.concatenate([grupo_a, grupo_b])
    rangos = stats.rankdata(todos)
    r_a, r_b = rangos[:4], rangos[4:]
    bp = axes[1].boxplot([r_a, r_b], tick_labels=["Grupo A", "Grupo B"], patch_artist=True, widths=0.45)
    for patch, color in zip(bp["boxes"], ["#dc2626", "#2563eb"]):
        patch.set_facecolor(color)
        patch.set_alpha(0.6)
    axes[1].set_title(f"Escala de rangos (Mann-Whitney U)\nU = {u_stat:.0f} | p = {p_val:.3f}",
                      fontweight="bold")
    axes[1].set_ylabel("Rango asignado (1 a 8)")

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "mann_whitney_u.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    plot_intervalos_confianza()
    plot_hipotesis_errores_potencia()
    plot_ttest_welch()
    plot_anova_un_factor()
    plot_tukey_hsd()
    plot_chi_cuadrado()
    plot_mann_whitney_u()
    print(f"Gráficas generadas correctamente en: {ASSETS_DIR}")
