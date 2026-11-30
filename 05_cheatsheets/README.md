# 📊 Statistical \& Data Science Cheatsheets


Colección modular de hojas de referencia rápida sobre estadística aplicada y análisis de datos. Cada módulo está diseñado como una unidad autocontenida con **intuición práctica**, **criterios de decisión**, **fórmulas matemáticas**, **implementación en Python** y **visualizaciones reproducibles**.


---



## 🗂️ Índice de Módulos

```text
05_cheatsheets/

├── README.md

├── 01_estadistica_descriptiva/ # Media, mediana, varianza, std, IQR, CV, skew, kurtosis

├── 02_probabilidad_y_distribuciones/ # Bayes, Normal, Binomial, Poisson, Chi2, t-Student, F

├── 03_correlacion_y_asociacion/ # Covarianza, Pearson, Spearman, Kendall, Cramér's V

├── 04_inferencia_y_tests_hipotesis/ # p-value, Z-test, t-test, ANOVA, Chi-cuadrado (χ²), Mann-Whitney

├── 05_regresion_y_diagnostico/ # OLS, R², residuos, homocedasticidad, VIF, regresión logística

├── 06_reduccion_dimensionalidad/ # PCA, matriz de covarianza, autovalores/autovectores

└── 07_series_temporales/ # Estacionariedad (ADF/KPSS), ACF/PACF, descomposición, ARIMA
```


## 🗂️ Índice de Módulos

| # | Módulo | Conceptos Cubiertos | Estado |
| :--- | :--- | :--- | :---: |
| **01** | [Estadística Descriptiva](./01_estadistica_descriptiva/) | Media, Mediana, Varianza ($s^2$), Desviación Estándar ($s$), $IQR$, $CV$, Asimetría (*Skewness*), Curtosis | ✅ Listo |
| **02** | [Probabilidad y Distribuciones](./02_probabilidad_y_distribuciones/) | Teorema de Bayes, Normal, Binomial, Poisson, Chi-cuadrado ($\chi^2$), $t$-Student, $F$ de Snedecor | 🚧 En progreso |
| **03** | [Correlación y Asociación](./03_correlacion_y_asociacion/) | Covarianza, Pearson ($r$), Spearman ($\rho$), Kendall ($\tau$), V de Cramér | ⏳ Pendiente |
| **04** | [Inferencia y Tests de Hipótesis](./04_inferencia_y_tests_hipotesis/) | $p$-value, Intervalos de Confianza, $Z$-test, $t$-test, ANOVA, Chi-cuadrado ($\chi^2$), Mann-Whitney | ⏳ Pendiente |
| **05** | [Regresión y Diagnóstico](./05_regresion_y_diagnostico/) | OLS, $R^2$ / $R^2$ ajustado, Análisis de residuos, Homocedasticidad, VIF, Regresión Logística | ⏳ Pendiente |
| **06** | [Reducción de Dimensionalidad](./06_reduccion_dimensionalidad/) | PCA, Estandarización, Matriz de Covarianza, Autovalores y Autovectores, Varianza Explicada | ⏳ Pendiente |
| **07** | [Series Temporales](./07_series_temporales/) | Descomposición, Estacionariedad (ADF / KPSS), Diferenciación, ACF / PACF, ARIMA, Time Series Split | ⏳ Pendiente |

---



## 🧭 Guía Rápida: ¿Qué módulo abrir?

* **Quiero resumir una columna numérica y detectar *outliers*:** $\rightarrow$ [01. Estadística Descriptiva](./01_estadistica_descriptiva/)
* **Necesito modelar incertidumbre o entender la distribución de un estadístico:** $\rightarrow$ [02. Probabilidad y Distribuciones](./02_probabilidad_y_distribuciones/)
* **Quiero medir si dos variables se mueven juntas (numéricas o categóricas):** $\rightarrow$ [03. Correlación y Asociación](./03_correlacion_y_asociacion/)
* **Necesito comprobar si una diferencia entre grupos es estadísticamente significativa:** $\rightarrow$ [04. Inferencia y Tests de Hipótesis](./04_inferencia_y_tests_hipotesis/)
* **Voy a ajustar un modelo lineal/logístico y validar sus supuestos:** $\rightarrow$ [05. Regresión y Diagnóstico](./05_regresion_y_diagnostico/)
* **Tengo demasiadas variables correlacionadas y quiero comprimir información:** $\rightarrow$ [06. Reducción de Dimensionalidad](./06_reduccion_dimensionalidad/)
* **Mis datos tienen orden cronológico, rezagos (*lags*) o estacionalidad:** $\rightarrow$ [07. Series Temporales](./07_series_temporales/)

---



## 🏗️ Estructura de Cada Módulo

Cada subcarpeta sigue exactamente la misma arquitectura para garantizar reproducibilidad y lectura rápida:

```text
XX_nombre_del_modulo/
├── README.md      # Fórmulas en LaTeX, reglas de uso, snippets en Python e interpretación
├── plots.py       # Script independiente en Matplotlib/SciPy para regenerar las figuras
└── assets/        # Gráficos en alta resolución (.png) incrustados en el README
```

## Requisitos para regenerar los gráficos

```bash
pip install numpy scipy matplotlib seaborn statsmodels
```