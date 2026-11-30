from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "#F8F9FA",
    "axes.edgecolor": "#CCCCCC",
    "axes.grid": True,
    "grid.alpha": 0.4,
    "font.size": 10,
})

ASSETS_DIR = Path(__file__).parent / "assets"
ASSETS_DIR.mkdir(exist_ok=True)


def plot_tendencia_y_dispersion():
    np.random.seed(42)
    normal_data = np.random.normal(loc=50, scale=10, size=1000)
    skewed_data = np.random.lognormal(mean=3.5, sigma=0.6, size=1000)

    fig, axes = plt.subplots(2, 2, figsize=(12, 7.2))
    fig.suptitle(
        "Tendencia Central y Dispersión: Simétrica vs. Asimétrica con Outliers",
        fontsize=13,
        fontweight="bold",
    )

    datasets = [
        (
            normal_data,
            "Distribución Simétrica (Normal)\nUsar Media y Desviación Estándar",
            axes[0, 0],
            axes[1, 0],
        ),
        (
            skewed_data,
            "Distribución Asimétrica Positiva (Sesgada)\nUsar Mediana e IQR",
            axes[0, 1],
            axes[1, 1],
        ),
    ]

    for data, title, ax_hist, ax_box in datasets:
        mean_val = np.mean(data)
        median_val = np.median(data)
        std_val = np.std(data, ddof=1)
        q25, q75 = np.percentile(data, [25, 75])

        ax_hist.hist(
            data,
            bins=35,
            density=True,
            alpha=0.55,
            color="#4A90E2",
            edgecolor="white",
        )
        kde_x = np.linspace(min(data), max(data), 300)
        ax_hist.plot(kde_x, stats.gaussian_kde(data)(kde_x), color="#1D3557", lw=2)

        ax_hist.axvline(
            mean_val,
            color="#E63946",
            linestyle="--",
            lw=2.2,
            label=f"Media: {mean_val:.1f}",
        )
        ax_hist.axvline(
            median_val,
            color="#2A9D8F",
            linestyle="-",
            lw=2.2,
            label=f"Mediana: {median_val:.1f}",
        )
        ax_hist.axvspan(
            mean_val - std_val,
            mean_val + std_val,
            color="#E63946",
            alpha=0.1,
            label=f"±1s ({std_val:.1f})",
        )

        ax_hist.set_title(title, fontweight="bold")
        ax_hist.set_ylabel("Densidad")
        ax_hist.legend(loc="upper right", fontsize=8.5)

        ax_box.boxplot(
            data,
            vert=False,
            patch_artist=True,
            widths=0.45,
            boxprops=dict(facecolor="#A8DADC", color="#1D3557"),
            medianprops=dict(color="#2A9D8F", lw=2.5),
            flierprops=dict(
                marker="o", markerfacecolor="#E63946", markersize=4, alpha=0.6
            ),
        )
        ax_box.set_yticks([])
        ax_box.set_xlabel(
            f"IQR (Q3 - Q1) = {q75 - q25:.1f}   |   Q1 = {q25:.1f}, Q3 = {q75:.1f}"
        )

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.savefig(ASSETS_DIR / "tendencia_dispersion.png", dpi=150)
    plt.close()


def plot_regla_empirica_y_tukey():
    fig, axes = plt.subplots(2, 1, figsize=(11, 6.5))
    fig.suptitle(
        "Detección de Valores Extremos: Regla Empírica (Normal) vs. Criterio de Tukey (IQR)",
        fontsize=13,
        fontweight="bold",
    )

    # Panel 1: Regla Empírica (68 - 95 - 99.7)
    x = np.linspace(-4, 4, 500)
    y = stats.norm.pdf(x, 0, 1)
    axes[0].plot(x, y, color="#1D3557", lw=2)
    axes[0].fill_between(
        x, y, where=(np.abs(x) <= 1), color="#2A9D8F", alpha=0.35, label="±1σ (68.27%)"
    )
    axes[0].fill_between(
        x,
        y,
        where=((np.abs(x) > 1) & (np.abs(x) <= 2)),
        color="#4A90E2",
        alpha=0.3,
        label="±2σ (95.45%)",
    )
    axes[0].fill_between(
        x,
        y,
        where=((np.abs(x) > 2) & (np.abs(x) <= 3)),
        color="#F4A261",
        alpha=0.35,
        label="±3σ (99.73%)",
    )
    axes[0].set_title(
        "Regla Empírica (Solo válida en distribuciones aproximadamente Normales)",
        fontweight="bold",
    )
    axes[0].set_xticks([-3, -2, -1, 0, 1, 2, 3])
    axes[0].set_xticklabels(
        ["μ - 3σ", "μ - 2σ", "μ - 1σ", "μ", "μ + 1σ", "μ + 2σ", "μ + 3σ"]
    )
    axes[0].set_ylabel("Densidad")
    axes[0].legend(loc="upper right", fontsize=9)

    # Panel 2: Anatomía de Boxplot y Criterio de Tukey
    np.random.seed(7)
    sample = np.concatenate([np.random.normal(50, 8, 95), [18, 22, 82, 88]])
    q1, med, q3 = np.percentile(sample, [25, 50, 75])
    iqr = q3 - q1
    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr

    axes[1].boxplot(
        sample,
        vert=False,
        patch_artist=True,
        widths=0.35,
        boxprops=dict(facecolor="#A8DADC", color="#1D3557", lw=1.5),
        medianprops=dict(color="#E63946", lw=2.5),
        whiskerprops=dict(color="#1D3557", lw=1.5),
        capprops=dict(color="#1D3557", lw=1.5),
        flierprops=dict(
            marker="o",
            markerfacecolor="#E63946",
            markersize=7,
            label="Outliers (< Q1 - 1.5·IQR o > Q3 + 1.5·IQR)",
        ),
    )

    axes[1].axvline(
        lower_fence, color="#E63946", linestyle=":", lw=1.8, label="Bigotes límite (1.5 × IQR)"
    )
    axes[1].axvline(upper_fence, color="#E63946", linestyle=":", lw=1.8)
    axes[1].annotate(
        f"Q1 ({q1:.1f})",
        xy=(q1, 1.22),
        ha="center",
        fontweight="bold",
        color="#1D3557",
    )
    axes[1].annotate(
        f"Mediana ({med:.1f})",
        xy=(med, 1.28),
        ha="center",
        fontweight="bold",
        color="#E63946",
    )
    axes[1].annotate(
        f"Q3 ({q3:.1f})",
        xy=(q3, 1.22),
        ha="center",
        fontweight="bold",
        color="#1D3557",
    )
    axes[1].set_ylim(0.6, 1.5)
    axes[1].set_yticks([])
    axes[1].set_title(
        "Criterio de Tukey (No paramétrico: no asume normalidad)", fontweight="bold"
    )
    axes[1].legend(loc="lower right", fontsize=8.5)

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.savefig(ASSETS_DIR / "regla_empirica_iqr.png", dpi=150)
    plt.close()


def plot_asimetria_y_curtosis():
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
    fig.suptitle(
        "Forma de la Distribución: Asimetría (Skewness) y Curtosis (Kurtosis)",
        fontsize=13,
        fontweight="bold",
    )

    # Panel 1: Asimetría
    x_skew = np.linspace(-6, 6, 400)
    axes[0].plot(
        x_skew,
        stats.skewnorm.pdf(x_skew, a=-5, loc=1.5, scale=2),
        label="Sesgo Negativo (Skew < 0)\nMedia < Mediana < Moda",
        color="#E63946",
        lw=2.2,
    )
    axes[0].plot(
        x_skew,
        stats.norm.pdf(x_skew, loc=0, scale=1.2),
        label="Simétrica (Skew ≈ 0)\nMedia ≈ Mediana ≈ Moda",
        color="#1D3557",
        lw=2.2,
        linestyle="--",
    )
    axes[0].plot(
        x_skew,
        stats.skewnorm.pdf(x_skew, a=5, loc=-1.5, scale=2),
        label="Sesgo Positivo (Skew > 0)\nModa < Mediana < Media",
        color="#2A9D8F",
        lw=2.2,
    )
    axes[0].set_title("Asimetría (Skewness)", fontweight="bold")
    axes[0].set_ylabel("Densidad")
    axes[0].legend(fontsize=8.5)

    # Panel 2: Curtosis
    x_kurt = np.linspace(-5, 5, 400)
    axes[1].plot(
        x_kurt,
        stats.laplace.pdf(x_kurt, scale=0.8),
        label="Leptocúrtica (Excess Kurt > 0)\nPico agudo y colas pesadas",
        color="#E63946",
        lw=2.2,
    )
    axes[1].plot(
        x_kurt,
        stats.norm.pdf(x_kurt, scale=1),
        label="Mesocúrtica (Excess Kurt = 0)\nDistribución Normal",
        color="#1D3557",
        lw=2.2,
        linestyle="--",
    )
    axes[1].plot(
        x_kurt,
        stats.uniform.pdf(x_kurt, loc=-2.2, scale=4.4),
        label="Platicúrtica (Excess Kurt < 0)\nAplanada y colas ligeras",
        color="#2A9D8F",
        lw=2.2,
    )
    axes[1].set_title("Exceso de Curtosis (Excess Kurtosis)", fontweight="bold")
    axes[1].legend(fontsize=8.5)

    plt.tight_layout(rect=[0, 0, 1, 0.92])
    plt.savefig(ASSETS_DIR / "asimetria_curtosis.png", dpi=150)
    plt.close()


def plot_transformaciones():
    np.random.seed(123)
    raw = np.random.exponential(scale=2.0, size=1000) + 0.5
    log_t = np.log(raw)
    boxcox_t, lam = stats.boxcox(raw)
    z_t = (raw - np.mean(raw)) / np.std(raw, ddof=1)

    fig, axes = plt.subplots(1, 4, figsize=(14, 3.8))
    fig.suptitle(
        "Efecto de las Transformaciones y Escalado sobre una Variable Asimétrica",
        fontsize=12.5,
        fontweight="bold",
    )

    series = [
        (raw, "Original (Exponencial)\nSesgada a la derecha", "#E63946"),
        (z_t, "Z-Score (Tipificación)\nμ = 0, σ = 1 (misma forma)", "#F4A261"),
        (log_t, "Transformación Log\nComprime cola derecha", "#4A90E2"),
        (boxcox_t, f"Box-Cox (λ = {lam:.2f})\nAproxima Normalidad", "#2A9D8F"),
    ]

    for ax, (arr, title, color) in zip(axes, series):
        ax.hist(arr, bins=30, density=True, color=color, alpha=0.65, edgecolor="white")
        ax.set_title(title, fontsize=9.5, fontweight="bold")
        ax.set_yticks([])

    plt.tight_layout(rect=[0, 0, 1, 0.90])
    plt.savefig(ASSETS_DIR / "transformaciones_escalado.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    plot_tendencia_y_dispersion()
    plot_regla_empirica_y_tukey()
    plot_asimetria_y_curtosis()
    plot_transformaciones()
    print(f"Gráficos generados correctamente en: {ASSETS_DIR}")