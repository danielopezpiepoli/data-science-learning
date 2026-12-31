# 04. Inferencia Estadística y Tests de Hipótesis

Guía de referencia rápida para pasar de los datos de una muestra a **conclusiones sobre toda la población**, cuantificando el margen de error y evaluando con rigor si una diferencia observada es real o producto del azar (A/B testing, comparación de grupos, análisis categórico y pruebas no paramétricas).

---

## Script de visualizaciones: `05_cheatsheets/04_inferencia_y_tests_hipotesis/plots.py`
Este script crea automáticamente la subcarpeta `assets/` y genera **6 figuras de alta resolución** (una para cada concepto/prueba del documento):
1. `intervalos_confianza.png`: Simulación de 20 intervalos de confianza al 95% mostrando cuántos capturan la verdadera media poblacional ($\mu$) y cuántos fallan por azar.
2. `hipotesis_errores_potencia.png`: Curvas de $H_0$ y $H_1$ ilustrando el nivel de significancia ($\alpha$, Error Tipo I), el Error Tipo II ($\beta$), la potencia estadística ($1 - \beta$) y la región de rechazo.
3. `ttest_welch.png`: Comparación visual de dos grupos independientes (Checkout A vs. Checkout B) con sus medias y distribuciones.
4. `anova_un_factor.png`: Comparación de tres canales de venta (A, B y C) mostrando variabilidad **entre** grupos vs. **dentro** de grupos.
5. `chi_cuadrado_independencia.png`: Frecuencias observadas vs. frecuencias esperadas bajo independencia en una tabla de contingencia $2 \times 2$.
6. `mann_whitney_u.png`: Dos grupos con un *outlier* extremo que distorsiona la media ($t$-test) pero no altera la comparación por rangos (Mann-Whitney U).
---

## 🧭 Tabla de Decisión Rápida

| Pregunta / Escenario en tus datos | Prueba / Herramienta | Tipo de variables | Supuesto clave |
| :--- | :--- | :--- | :--- |
| **Estimar un rango probable para $\mu$ ($\sigma$ conocida o $n \ge 30$)** | Intervalo de Confianza ($Z$) | 1 Cuantitativa | Muestra aleatoria; normalidad o TLC ($n \ge 30$). |
| **Estimar un rango probable para $\mu$ ($\sigma$ desconocida, $n < 30$)** | Intervalo de Confianza ($t$) | 1 Cuantitativa | Población aproximadamente normal; usa $t_{n-1}$. |
| **Comparar la media de 1 muestra vs. un valor teórico $\mu_0$** | $t$-test de 1 muestra | 1 Cuantitativa | Normalidad o $n \ge 30$. |
| **Comparar las medias de 2 grupos distintos (ej. A/B test)** | $t$-test independiente (Welch) | 1 Cualitativa (2 grupos) vs. 1 Cuantitativa | Independencia y normalidad; Welch no exige varianzas iguales. |
| **Comparar las medias de 3 o más grupos a la vez** | ANOVA de 1 factor ($F$) | 1 Cualitativa ($k \ge 3$) vs. 1 Cuantitativa | Independencia, normalidad y varianzas similares. |
| **Comparar las medias de 3 o más grupos a la vez** | ANOVA de 1 factor ($F$) + Tukey HSD | 1 Cualitativa ($k \ge 3$) vs. 1 Cuantitativa | Independencia, normalidad y varianzas similares. |
| **Evaluar si 2 variables categóricas son independientes** | Chi-cuadrado ($\chi^2$) | 2 Cualitativas | Frecuencias esperadas $E_{ij} \ge 5$ en la mayoría de celdas. |
| **Comparar 2 grupos con asimetría fuerte u *outliers*** | Mann-Whitney U | 1 Cualitativa (2 grupos) vs. 1 Cuantitativa/Ordinal | No exige normalidad (trabaja sobre rangos). |

---

## 1. Error Estándar, Margen de Error e Intervalos de Confianza

- **Para qué sirve**: Estimar un **rango de valores plausibles** para un parámetro desconocido de la población (como la media $\mu$) a partir de una única muestra ($n$), cuantificando la incertidumbre propia del muestreo.
- **Cuándo usarlo**: Al reportar KPIs estimados desde muestras, métricas de encuestas o resultados de experimentos A/B (conviene acompañar un promedio puntual $\bar{x}$ con su intervalo de confianza).
- **Cómo leer la notación (Leyenda rápida)**:
  - $\bar{x}$ y $\mu$: **Media muestral** (calculada con tus datos) y **media poblacional** (valor real desconocido).
  - $\sigma$ y $s$: Desviación estándar **poblacional** (casi nunca se conoce en la práctica) y **muestral** (`ddof=1`).
  - $SE$ (*Standard Error*): **Error Estándar**; mide cuánto varía el promedio muestral $\bar{x}$ si repitieras el muestreo muchas veces.
  - $ME$ (*Margin of Error*): **Margen de Error**; es la mitad del ancho total del intervalo de confianza.
  - $Z_{\alpha/2}$ y $t_{\alpha/2,\ \nu}$: **Valores críticos** bilaterales que capturan la confianza deseada (para 95% de confianza, $\alpha = 0.05 \rightarrow \alpha/2 = 0.025$ en cada cola, dando $Z_{0.025} = 1.960$).
  - $\nu = n - 1$: **Grados de libertad** para la distribución $t$ de Student.

- **Fórmulas**:
  - **Con $\sigma$ conocida ( o muestra grande $n \ge 30$ usando $Z$ ):**

$$SE = \frac{\sigma}{\sqrt{n}} \qquad \vert{} \qquad ME = Z_{\alpha/2} \cdot SE \qquad \vert{} \qquad IC = \bar{x} \pm Z_{\alpha/2} \cdot \frac{\sigma}{\sqrt{n}}$$

  - **Con $\sigma$ desconocida y muestra pequeña ( $n < 30$ usando $t$ de Student ):**

$$SE = \frac{s}{\sqrt{n}} \qquad \vert{} \qquad ME = t_{\alpha/2,\ n-1} \cdot SE \qquad \vert{} \qquad IC = \bar{x} \pm t_{\alpha/2,\ n-1} \cdot \frac{s}{\sqrt{n}}$$

- **Cómo interpretar los resultados**:
  - **Qué significa un "95% de confianza":** **No** significa que exista un 95% de probabilidad de que $\mu$ caiga dentro de *este* intervalo ya calculado (el valor real $\mu$ es fijo). Significa que si repitieras el proceso de muestreo 100 veces bajo las mismas condiciones, aproximadamente **95 de los 100 intervalos construidos** lograrían capturar al verdadero $\mu$.
  - **Precisión:** Un intervalo más estrecho implica mayor precisión. Como $n$ está dentro de $\sqrt{n}$, para reducir el Margen de Error a la mitad necesitas cuadruplicar ($4\times$) el tamaño de la muestra.

![Intervalos de Confianza al 95%](assets/intervalos_confianza.png)

- **Ejemplo manual (Tiempo medio de respuesta de soporte con $n = 9$)**:

  - **Cómo llegan los datos crudos:** En tu sistema de tickets tomas una muestra piloto de $n = 9$ tickets resueltos y anotas cuántos minutos tardó cada uno:

    | `id_ticket` | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
    | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
    | **`minutos`** | 11 | 13 | 10 | 12 | 14 | 11 | 12 | 13 | 12 |

    Como **no conoces $\sigma$ poblacional** y **$n = 9 < 30$**, debes usar **$t$ de Student** con $\nu = 9 - 1 = 8$.

  - **Paso 1 (Media $\bar{x}$ y desviación muestral $s$):**
    - $\bar{x} = \frac{11 + 13 + 10 + 12 + 14 + 11 + 12 + 13 + 12}{9} = \frac{108}{9} = 12.0\text{ min}$.
    - $s = \sqrt{\frac{\sum (x_i - 12)^2}{9 - 1}} = \sqrt{\frac{1 + 1 + 4 + 0 + 4 + 1 + 0 + 1 + 0}{8}} = \sqrt{\frac{12}{8}} = \sqrt{1.5} \approx 1.225\text{ min}$.

  - **Paso 2 (Error Estándar $SE$):**

    $$SE = \frac{1.225}{\sqrt{9}} = \frac{1.225}{3} \approx 0.408\text{ min}$$

  - **Paso 3 (Valor crítico y Margen de Error $ME$ al 95%):** Para $\nu = 8$ bilateral, $t_{0.025,\ 8} = 2.306$:

    $$ME = 2.306 \times 0.408 \approx 0.942\text{ min}$$

  - **Paso 4 (Intervalo de Confianza):**

$$IC_{95} = 12.0 \pm 0.942 = [11.06,\ 12.94]\text{ min}$$

- **Conclusión práctica**: Estimamos con un 95% de confianza que el verdadero tiempo medio de respuesta está entre **11.06 y 12.94 minutos**. Si el SLA objetivo es 10 minutos, el intervalo completo queda por encima de 10, indicando un incumplimiento real.

```python
import numpy as np
import scipy.stats as stats

tiempos = np.array([11, 13, 10, 12, 14, 11, 12, 13, 12])
n = len(tiempos)
x_bar = tiempos.mean()
s = tiempos.std(ddof=1)
se = s / np.sqrt(n)  # 0.4082 min

# Intervalo de Confianza al 95% usando t-Student (sigma desconocida, n < 30)
ic_inf, ic_sup = stats.t.interval(confidence=0.95, df=n - 1, loc=x_bar, scale=se)
# (11.0586, 12.9414) -> ME = 0.9414 min
```

---

## 2. Lógica del Contraste de Hipótesis (p-value, Errores y Potencia)

- **Para qué sirve**: Evaluar formalmente si los datos observados aportan evidencia suficiente para rechazar una suposición de partida (ausencia de efecto o diferencia).
- **Cuándo usarlo**: En experimentos A/B, validación de cambios de producto, auditorías de calidad o evaluación de modelos antes de tomar una decisión de negocio.
- **Cómo leer la notación (Leyenda rápida)**:
  - $H_0$ (Hipótesis nula): Representa el status quo, "no hay efecto" o "las medias son iguales" ( $\mu_A = \mu_B$ ). Se asume cierta al inicio.
  - $H_1$ (Hipótesis alternativa): Lo que quieres demostrar ("hay una diferencia real", $\mu_A \ne \mu_B$ ).
  - Nivel de significancia ( $\alpha$ ): Umbral máximo de riesgo que aceptas para equivocarte rechazando una $H_0$ verdadera (por convención suele fijarse en $\alpha = 0.05$, es decir, 5%).
  - p-value: Probabilidad de observar un resultado igual o más extremo que el de tu muestra, suponiendo que $H_0$ es verdadera.
  - Error Tipo I ( $\alpha$, falso positivo ): Rechazar $H_0$ cuando en realidad era cierta (lanzar un cambio inútil pensando que funciona).
  - Error Tipo II ( $\beta$, falso negativo ): No rechazar $H_0$ cuando en realidad era falsa (descartar un cambio bueno por falta de muestra).
  - Potencia estadística ( $1 - \beta$ ): Probabilidad de detectar un efecto real cuando de verdad existe (se suele buscar al menos 80%).

- Fórmula conceptual (Estadístico $Z$ de prueba en 1 muestra):
$$Z = \frac{\bar{x} - \mu_0}{SE} = \frac{\bar{x} - \mu_0}{\sigma / \sqrt{n}}$$

- **Cómo interpretar el p-value y tomar la decisión**:

| Resultado | Decisión estadística | Qué significa (sin caer en trampas) |
|:---|:---|:---|
| p-value $\le \alpha$ | Rechazas $H_0$ | El resultado sería demasiado improbable bajo puro azar; hay evidencia estadísticamente significativa a favor de $H_1$. |
| p-value $> \alpha$ | No rechazas $H_0$ | No hay evidencia suficiente para afirmar que existe un efecto (ojo: no "demuestra" que $H_0$ sea cierta, solo que la muestra no permite descartarla). |

> Trampa clásica: El p-value no es la probabilidad de que $H_0$ sea verdadera. Además, con muestras gigantes ($n = 1{,}000{,}000$), una diferencia diminuta e irrelevante para el negocio puede dar un p-value $< 0.001$; por eso revisa siempre tanto la significancia estadística (p-value) como la relevancia práctica (tamaño del efecto o intervalo de confianza).

| Realidad \ Decisión |	No rechazar $H_0$ | Rechazar $H_0$ |
|:---|:---|:---|
| $H_0$ es Verdadera | Decisión correcta ( $1 - \alpha$ ) | Error Tipo I ($\alpha$ — Falso Positivo) |
| $H_0$ es Falsa | Error Tipo II ( $\beta$ — Falso Negativo ) | Decisión correcta ( Potencia $1 - \beta$ ) |


![Hipótesis H0 vs H1, Errores Tipo I y II y Potencia](assets/hipotesis_errores_potencia.png)

- Ejemplo manual (¿Mejoró la tasa de conversión histórica de una landing page?):
  - Cómo llegan los datos crudos: Tu landing page tiene una tasa histórica conocida de conversión del 10% ($p_0 = 0.10$). Pruebas un nuevo diseño con $n = 400$ visitantes y 52 compran ($\hat{p} = \frac{52}{400} = 0.13$, es decir, 13%).
  - Planteamiento ($\alpha = 0.05$, prueba de cola derecha):
    - $H_0: p = 0.10$ (el nuevo diseño no mejora nada; el 13% fue suerte).
    - $H_1: p > 0.10$ (el nuevo diseño sí aumenta la conversión).
  - Paso 1 (Error Estándar bajo $H_0$):
    $$SE_0 = \sqrt{\frac{p_0(1 - p_0)}{n}} = \sqrt{\frac{0.10 \times 0.90}{400}} = \sqrt{0.000225} = 0.015$$
  - Paso 2 (Estadístico $Z$):
    $$Z = \frac{\hat{p} - p_0}{SE_0} = \frac{0.13 - 0.10}{0.015} = +2.00$$
  - Paso 3 (Cálculo del p-value): En una Normal Estándar $\mathcal{N}(0, 1)$, la probabilidad de observar un valor en la cola derecha $Z \ge +2.00$ es 0.0228 (2.28%).
  - Conclusión práctica: Como p-value $= 0.0228 \le \alpha$ ($0.05$), rechazas $H_0$: es muy poco probable obtener 52 compras de 400 por puro azar si la tasa real siguiera siendo 10%. Hay evidencia estadística de que el nuevo diseño mejora la conversión.

```python
import numpy as np
import scipy.stats as stats

exitos, n, p0 = 52, 400, 0.10
p_hat = exitos / n  # 0.13

# Prueba Z de 1 proporción (cola derecha: H1: p > 0.10)
se0 = np.sqrt(p0 * (1 - p0) / n)           # 0.015
z_stat = (p_hat - p0) / se0                # 2.00
p_val = stats.norm.sf(z_stat)              # 0.02275 (cola derecha)
print(f"Z = {z_stat:.2f}, p-value = {p_val:.4f}")
```

---

## 3. Pruebas Paramétricas ($t$-test y ANOVA)

Las pruebas paramétricas asumen que los datos provienen (aproximadamente) de distribuciones normales y trabajan sobre medias y varianzas.


a. $t$-test Independiente (de Welch) — Comparar 2 medias:

- **Para qué sirve**: Evaluar si la diferencia entre las medias de dos grupos independientes ($\bar{x}_A$ y $\bar{x}_B$) es estadísticamente significativa.
- **Cuándo usarlo**: En experimentos A/B con variable objetivo numérica continua (ej. tiempo de compra, ticket medio, latencia) donde comparas exactamente 2 variantes.
- **Cómo leer la notación (Leyenda rápida)**:
  - $\bar{x}_A, \bar{x}_B$ son las medias de cada grupo; 
  - $s_A^2, s_B^2$ sus varianzas muestrales; 
  - $n_A, n_B$ sus tamaños muestrales. 
  La versión de Welch (equal_var=False) es la recomendada por defecto porque no exige que ambos grupos tengan la misma varianza.

- **Fórmula**:
  $$t = \frac{\bar{x}_A - \bar{x}_B}{\sqrt{\frac{s_A^2}{n_A} + \frac{s_B^2}{n_B}}}$$

- **Cómo interpretar los resultados**:
  - Un $\vert{}t\vert{}$ grande genera un p-value pequeño. 
  - Si p-value $\le 0.05$, concluyes que las medias poblacionales de ambos grupos difieren significativamente.

![t-test independiente de Welch: Checkout A vs Checkout B](assets/ttest_welch.png)

- **Ejemplo manual (A/B test de tiempo de compra en segundos)**:
  - **Cómo llegan los datos crudos:** Tienes una tabla de $N = 10$ compras divididas en dos versiones del botón de pago (checkout_actual = Grupo A; checkout_nuevo = Grupo B), midiendo cuántos segundos tardó cada usuario en completar la compra:

  | id_usuario | version_checkout (Cualitativa) | segundos_compra (Cuantitativa) |
  |:---|:---|:---|
  | 1 | A (Actual) | 45 |
  | 2 | A (Actual) | 48 |
  | 3 | A (Actual) | 50 |
  | 4 | A (Actual) | 47 |
  | 5 | A (Actual) | 45 |
  | 6 | B (Nuevo) | 38 |
  | 7 | B (Nuevo) | 40 |
  | 8 | B (Nuevo) | 39 |
  | 9 | B (Nuevo) | 41 |
  | 10 | B (Nuevo) | 37 |

  - Paso 1 (Resumen por grupo):
    - Grupo A (Checkout actual, $n_A = 5$): [45, 48, 50, 47, 45] $\implies \bar{x}_A = \frac{45+48+50+47+45}{5} = 47.0\text{ s}$, $\quad s_A^2 = \frac{18.0}{4} = 4.5$.
    - Grupo B (Checkout nuevo, $n_B = 5$): [38, 40, 39, 41, 37] $\implies \bar{x}_B = \frac{38+40+39+41+37}{5} = 39.0\text{ s}$, $\quad s_B^2 = \frac{10.0}{4} = 2.5$.
  
  - Paso 2 (Cálculo del estadístico $t$ de Welch):
    $$t = \frac{47.0 - 39.0}{\sqrt{\frac{4.5}{5} + \frac{2.5}{5}}} = \frac{8.0}{\sqrt{0.9 + 0.5}} = \frac{8.0}{\sqrt{1.4}} \approx +6.76$$

- **Conclusión práctica**: Con $t = +6.76$ (p-value $\approx 0.0002 < 0.05$), el nuevo checkout reduce significativamente el tiempo de compra en $8$ segundos en promedio.

```python
import numpy as np
import scipy.stats as stats

grupo_a = np.array([45, 48, 50, 47, 45])
grupo_b = np.array([38, 40, 39, 41, 37])

# equal_var=False ejecuta el t-test de Welch (más seguro en la práctica)
t_stat, p_val = stats.ttest_ind(grupo_a, grupo_b, equal_var=False)
print(f"t = {t_stat:.3f}, p-value = {p_val:.4f}")  # t = 6.761, p = 0.0002
```

b. ANOVA de un factor ($F$) — Comparar 3 o más medias:

- **Para qué sirve**: Evaluar simultáneamente si al menos una de las medias de $k \ge 3$ grupos es distinta ($H_0: \mu_1 = \mu_2 = \dots = \mu_k$), sin inflar el Error Tipo I como ocurriría si hicieras múltiples $t$-tests por pares.
- **Cuándo usarlo**: Al comparar el rendimiento de 3 o más campañas, sucursales, algoritmos o canales de adquisición sobre una variable numérica continua.
- **Cómo leer la notación (Leyenda rápida)**:
  - $k$ y $N$: Número de grupos ($k = 3$) y total de observaciones sumando todos los grupos ($N$).
  - $\text{SSB}$ (Sum of Squares Between): Variabilidad entre las medias de los grupos y la media global: $\sum n_j (\bar{x}_j - \bar{x})^2$.
  - $\text{SSW}$ (Sum of Squares Within): Variabilidad residual dentro de cada grupo: $\sum (x_{ij} - \bar{x}_j)^2$.
  - $\text{MSB}$ (Mean Square Between) es la varianza entre los promedios de los grupos ($\frac{\text{SSB}}{k - 1}$); 
  - $\text{MSW}$ (Mean Square Within) es la varianza residual dentro de cada grupo ($\frac{\text{SSW}}{N - k}$).

- **Fórmulas**:
  $$F = \frac{\text{MSB}}{\text{MSW}} = \frac{\text{SSB} / (k - 1)}{\text{SSW} / (N - k)}$$

- **Cómo interpretar los resultados**:
  - Si todos los grupos tienen la misma media real, $F \approx 1$ (la variación entre grupos es igual al ruido interno). 
  - Si $F$ es mucho mayor que $1$ y p-value $\le 0.05$, concluyes que al menos un grupo difiere (para saber cuál par específico es distinto, aplicas una prueba post-hoc como Tukey HSD).


![ANOVA de un factor: Comparación de 3 canales](assets/anova_un_factor.png)

- **Ejemplo manual (Ticket medio diario en 3 canales de venta, $N = 9$ días)**:
  - **Cómo llegan los datos crudos:** Registras el ticket medio (en euros) durante $3$ días por cada canal (A, B, C):

    | dia | canal_a | canal_b | canal_c |
    |:---|:---|:---|:---|
    | 1 | 19 | 20 | 29 |
    | 2 | 20 | 21 | 30 |
    | 3 | 21 | 22 | 31 |
    | Media ($\bar{x}_j$) | 20.0 | 21.0 | 30.0 |

    Media global: $\bar{x} = \frac{20 + 21 + 30}{3} = 23.67\text{ EUR}$.

  - Paso 1 (Variabilidad entre grupos — SSB y MSB, con $gl_1 = k - 1 = 2$):
    $$\text{SSB} = 3(20 - 23.67)^2 + 3(21 - 23.67)^2 + 3(30 - 23.67)^2 = 40.33 + 21.33 + 120.33 = 182.00$$

    $$\text{MSB} = \frac{182.00}{3 - 1} = 91.00$$
  
  - Paso 2 (Variabilidad dentro de grupos — SSW y MSW, con $gl_2 = N - k = 6$):
    - Canal A: $(19-20)^2 + (20-20)^2 + (21-20)^2 = 2.0$.
    - Canal B: $(20-21)^2 + (21-21)^2 + (22-21)^2 = 2.0$.
    - Canal C: $(29-30)^2 + (30-30)^2 + (31-30)^2 = 2.0$.

    $$\text{SSW} = 2.0 + 2.0 + 2.0 = 6.00 \qquad \implies \qquad \text{MSW} = \frac{6.00}{9 - 3} = 1.00$$

  - Paso 3 (Estadístico $F$):
    $$F = \frac{91.00}{1.00} = 91.00$$

- **Conclusión práctica**: Con $F = 91.00$ (p-value $\approx 0.00003 < 0.05$), rechazas $H_0$: no todos los canales tienen el mismo ticket medio. Visualmente (y con Tukey HSD), el Canal C (30 EUR) supera claramente a los canales A y B (20 y 21 EUR).


```python
import numpy as np
import scipy.stats as stats

canal_a = np.array([19, 20, 21])
canal_b = np.array([20, 21, 22])
canal_c = np.array([29, 30, 31])

f_stat, p_val = stats.f_oneway(canal_a, canal_b, canal_c)
print(f"F = {f_stat:.2f}, p-value = {p_val:.6f}")  # F = 91.00, p = 0.000032
```


#### Paso siguiente (*post-hoc*): Prueba HSD de Tukey (*Honestly Significant Difference*)

- **Para qué sirve**: Cuando ANOVA rechaza $H_0$ ($p\text{-value} \le 0.05$), solo sabes que **al menos uno** de los grupos es distinto, pero no **cuál**. Tukey HSD compara **todos los pares posibles** (ej. A vs. B, A vs. C, B vs. C) manteniendo controlada la tasa global de falsos positivos (Error Tipo I) al nivel $\alpha$.
- **Cuándo usarlo**: Exclusivamente **después** de un ANOVA significativo ($k \ge 3$ grupos) cuando quieres identificar exactamente qué pares de medias difieren. *(En la versión clásica se asumen tamaños de grupo iguales $n$ y varianzas homogéneas).*
- **Cómo leer la notación (Leyenda rápida)**:
  - $\text{HSD}$: **Diferencia Mínima Significativa** (*Honestly Significant Difference*). Es el umbral en las unidades originales de tus datos (ej. euros): si dos medias se separan al menos en $\text{HSD}$, la diferencia es real.
  - $q_{\alpha,\ k,\ N - k}$: Valor crítico de la **distribución del rango estudentizado** (parecida a la tabla $t$, pero depende del número de grupos $k$ y los grados de libertad del error $N - k$).
  - $\text{MSW}$: Varianza residual dentro de los grupos (*Mean Square Within*, **la misma que ya calculaste en ANOVA**).
  - $n$: Número de observaciones dentro de cada grupo (en diseño balanceado).
- **Fórmula**:

$$\text{HSD} = q_{\alpha,\ k,\ N - k} \cdot \sqrt{\frac{\text{MSW}}{n}}$$

- **Cómo interpretar los resultados**:
  - Calculas la diferencia absoluta entre cada par de medias $\vert{}\bar{x}_i - \bar{x}_j\vert{}$ y la comparas con $\text{HSD}$:
    - Si **$\vert{}\bar{x}_i - \bar{x}_j\vert{} > \text{HSD}$** (o equivalentemente *p-value* ajustado $\le \alpha$): esos dos grupos **son significativamente distintos**.
    - Si **$\vert{}\bar{x}_i - \bar{x}_j\vert{} \le \text{HSD}$** (*p-value* ajustado $> \alpha$): no hay evidencia suficiente para afirmar que difieran.

![Tukey HSD: Comparación por pares](assets/tukey_hsd.png)

- **Ejemplo manual (Continuación del ANOVA de los 3 canales de venta)**:
  - **Datos que ya tenemos de ANOVA:** $k = 3$ grupos (`A`, `B`, `C`), $n = 3$ días por grupo ($N = 9$), grados de libertad del error $N - k = 6$, $\text{MSW} = 1.00$, y medias $\bar{x}_A = 20.0$, $\bar{x}_B = 21.0$, $\bar{x}_C = 30.0\text{ EUR}$.
  - **Paso 1 (Valor crítico $q$):** Para $\alpha = 0.05$, $k = 3$ y $N - k = 6$, la tabla del rango estudentizado da $q_{0.05,\ 3,\ 6} = 4.339$.
  - **Paso 2 (Cálculo del umbral HSD):**

$$\text{HSD} = 4.339 \cdot \sqrt{\frac{1.00}{3}} = 4.339 \times 0.577 \approx 2.50\text{ EUR}$$

  - **Paso 3 (Comparación de todos los pares contra $\text{HSD} = 2.50\text{ EUR}$):**

    | Par comparado | $\vert{}\bar{x}_i - \bar{x}_j\vert{}$ | ¿Supera $\text{HSD} = 2.50$? | Decisión estadística |
    | :--- | :---: | :---: | :--- |
    | **Canal A vs. Canal B** | $\vert{}20.0 - 21.0\vert{} = 1.00\text{ EUR}$ | No ($1.00 \le 2.50$) | Sin diferencia significativa |
    | **Canal A vs. Canal C** | $\vert{}20.0 - 30.0\vert{} = 10.00\text{ EUR}$ | Sí ($10.00 > 2.50$) | **C supera significativamente a A** |
    | **Canal B vs. Canal C** | $\vert{}21.0 - 30.0\vert{} = 9.00\text{ EUR}$ | Sí ($9.00 > 2.50$) | **C supera significativamente a B** |

- **Conclusión práctica**: Gracias a Tukey HSD ya no nos quedamos en el *"alguno es distinto"* de ANOVA: ahora sabemos con rigor que los canales **A y B se comportan igual** (20 y 21 EUR no difieren significativamente), mientras que el **Canal C (30 EUR)** es el único que se separa de forma real de los otros dos.

```python
from scipy.stats import tukey_hsd

res = tukey_hsd(canal_a, canal_b, canal_c)
print(res)
# Pairwise Group Comparisons (95.0% Confidence Interval)
# (0 - 1) [A vs B]: Statistic = -1.00, p-value = 0.471  -> No hay diferencia real
# (0 - 2) [A vs C]: Statistic = -10.00, p-value = 0.000 -> C supera a A
# (1 - 2) [B vs C]: Statistic = -9.00, p-value = 0.000  -> C supera a B
```



---


## 4. Pruebas Categóricas y No Paramétricas ($\chi^2$ y Mann-Whitney U)

a. Prueba Chi-cuadrado de Independencia ($\chi^2$) — 2 Variables Cualitativas:

- **Para qué sirve**: Evaluar formalmente si existe una asociación estadísticamente significativa entre dos variables categóricas ($H_0$: las variables son independientes; no se afectan entre sí).
- **Cuándo usarlo**: En tablas de contingencia de negocio (ej. ¿el churn depende del tipo de plan?, ¿el método de pago influye en el fraude?), siempre que las frecuencias esperadas $E_{ij}$ sean $\ge 5$ en la mayoría de celdas.
- **Cómo leer la notación (Leyenda rápida)**:
  - $O_{ij}$: Frecuencia Observada (conteo real en tus datos) en la fila $i$, columna $j$.
  - $E_{ij} = \frac{\text{Total Fila}_i \times \text{Total Columna}_j}{N}$: Frecuencia Esperada si las variables fueran completamente independientes.
  - $\nu = (r - 1)(c - 1)$: Grados de libertad ($r$ = filas, $c$ = columnas). 
  
- **Fórmula**:
  $$\chi^2 = \sum_{i=1}^{r} \sum_{j=1}^{c} \frac{(O_{ij} - E_{ij})^2}{E_{ij}}$$

- **Cómo interpretar los resultados**:
  - Un $\chi^2$ cercano a $0$ indica que los conteos reales coinciden con lo esperado bajo independencia.
  - Si p-value $\le 0.05$, rechazas $H_0$ y concluyes que ambas variables están relacionadas (acompaña siempre con $V$ de Cramér del Módulo 03 para medir qué tan fuerte es esa relación).


![Prueba Chi-cuadrado: Observados vs Esperados](assets/chi_cuadrado_independencia.png)

- **Ejemplo manual (Tipo de plan vs. Abandono / Churn con $N = 200$)**:
  - **Cómo llegan los datos crudos:** En una tabla de contingencia cuentas cuántos clientes siguen activos y cuántos cancelaron (churn) según su plan:

    | Plan \ Estado	| Activo ($O$)  | Churn ($O$) | Total Fila |
    |:---|:---|:---|:---|
    | Básico | 60 (esp: 70) | 40 (esp: 30) | 100 |
    | Pro | 80 (esp: 70) | 20 (esp: 30) | 100 |
    | Total Columna | 140 | 60 | 200 |

  - Paso 1 (Frecuencias esperadas $E_{ij}$): Como el 30% de todos los clientes ($60/200$) hizo churn, bajo independencia cada plan de 100 clientes debería tener $E_{\text{Churn}} = 30$ y $E_{\text{Activo}} = 70$.
  
  - Paso 2 (Cálculo de $\chi^2$ con $\nu = (2 - 1)(2 - 1) = 1$):
    $$\chi^2 = \frac{(60 - 70)^2}{70} + \frac{(40 - 30)^2}{30} + \frac{(80 - 70)^2}{70} + \frac{(20 - 30)^2}{30} = 1.429 + 3.333 + 1.429 + 3.333 \approx 9.524$$

  - Paso 3 (Decisión): Para $\nu = 1$ y $\alpha = 0.05$, el umbral crítico es $\chi^2_{\text{crit}} = 3.841$. Como $9.524 > 3.841$, el p-value es 0.0020.

- **Conclusión práctica**: Como p-value $= 0.0020 < 0.05$, rechazas $H_0$: el tipo de plan y el churn no son independientes. Los clientes del plan Básico abandonan el doble que los del plan Pro (40% vs. 20%).


```python
import pandas as pd
import scipy.stats as stats

tabla = pd.DataFrame({"Activo": [60, 80], "Churn": [40, 20]}, index=["Basico", "Pro"])

chi2_stat, p_val, gl, esperados = stats.chi2_contingency(tabla, correction=False)
print(f"chi2 = {chi2_stat:.3f}, gl = {gl}, p-value = {p_val:.4f}")  # chi2 = 9.524, p = 0.0020 (< 0.05 -> el plan y el churn NO son independientes), gl = 1

```

b. Prueba U de Mann-Whitney — Alternativa No Paramétrica al $t$-test:

- **Para qué sirve**: Comparar si las distribuciones de dos grupos independientes están desplazadas una respecto a la otra sin asumir normalidad, trabajando sobre los rangos (posiciones ordenadas) en lugar de los valores crudos.
- **Cuándo usarla**: Con muestras pequeñas fuertemente asimétricas (ej. ingresos, tiempos de espera con colas largas), presencia de outliers extremos o variables ordinales (ej. encuestas tipo Likert de 1 a 5).
- **Cómo leer la notación (Leyenda rápida)**:
  - $n_1, n_2$: Número de observaciones en el Grupo 1 y en el Grupo 2.
  - $R_1$: Suma de las posiciones (rangos) que ocupan los datos del Grupo 1 tras juntar y ordenar ambos grupos de menor a mayor.

- **Fórmula**:
  $$U_1 = R_1 - \frac{n_1(n_1 + 1)}{2} \qquad \vert{} \qquad U = \min(U_1,\ n_1 n_2 - U_1)$$

- **Cómo interpretar los resultados**:
  - $U$ cuenta cuántas veces un valor de un grupo supera a un valor del otro grupo.
  - Si p-value $\le 0.05$, rechazas $H_0$ y concluyes que un grupo tiende a tomar valores mayores que el otro (inmune a outliers extremos que arruinarían un $t$-test).


![Mann-Whitney U: Resistencia frente a outliers](assets/mann_whitney_u.png)

- **Ejemplo manual (Satisfacción / gasto con un outlier extremo, $n_1 = 4, n_2 = 4$)**:
  - **Cómo llegan los datos crudos:** Comparas dos grupos de clientes donde el Grupo A tiene un outlier millonario (1000) que dispara su media:
    - Grupo A ($n_1 = 4$): [10, 12, 14, 1000]
    - Grupo B ($n_2 = 4$): [20, 22, 24, 26]

  - Paso 1 (Juntar todos los datos, ordenarlos de menor a mayor y asignar rangos del 1 al 8):

    | Valor ordenado | 10 | 12 | 14 | 20 | 22 | 24 | 26 | 1000 |
    |:---|:---|:---|:---|:---|:---|:---|:---|:---|
    | Grupo | A | A | A | B | B | B | B | A |
    | Rango | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
  
  - Paso 2 (Suma de rangos del Grupo A y cálculo de $U$):
    - $R_1 = 1 + 2 + 3 + 8 = 14$.
    - $U_1 = 14 - \frac{4(4 + 1)}{2} = 14 - 10 = 4$.
    - $U_2 = (4 \times 4) - 4 = 12$.
    - $U = \min(4, 12) = 4$.

- **Conclusión práctica**: Aunque un $t$-test se volvería loco por culpa del 1000 (dando una media altísima para A), Mann-Whitney U simplemente ve que 3 de los 4 valores de A quedaron por debajo de todos los de B ($U = 4$, p-value $= 0.343$ por tener solo 4 datos por grupo; con muestras un poco más grandes detectaría la diferencia real sin dejarse engañar por el outlier).


```python
import numpy as np
import scipy.stats as stats

grupo_a = np.array([10, 12, 14, 1000])
grupo_b = np.array([20, 22, 24, 26])

u_stat, p_val = stats.mannwhitneyu(grupo_a, grupo_b, alternative="two-sided")
print(f"U = {u_stat:.1f}, p-value = {p_val:.4f}")  # U = 4.0, p = 0.3429 (detecta que la mayoría de A está debajo de B sin dejarse engañar por el 1000)
```

---

## 🎨 Regenerar Visualizaciones

Para generar o actualizar las imágenes de la carpeta `assets/`, ejecuta desde la raíz del repositorio:

```bash
python 05_cheatsheets/04_inferencia_y_tests_hipotesis/plots.py
```