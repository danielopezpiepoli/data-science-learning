# 01. Estadística Descriptiva y Dispersión (Univariante)

Guía de referencia rápida para resumir, medir la dispersión, detectar *outliers* y evaluar la forma de **una sola variable numérica**.

---

## Script de visualizaciones: `cheatsheets/01_estadistica_descriptiva/plots.py`
Este script crea automáticamente la subcarpeta assets/ y genera 3 figuras de alta resolución que ilustran cada sección del documento:
1. `tendencia_dispersion.png`: Comparación entre una distribución simétrica y una asimétrica con outliers (mostrando Media, Mediana, $\pm 1s$, $IQR$ y valores atípicos).
2. `regla_empirica_iqr.png`: Anatomía de la regla empírica ($68\% - 95\% - 99.7\%$) frente a la detección no paramétrica de outliers de Tukey ($Q_1 - 1.5 \cdot IQR$ y $Q_3 + 1.5 \cdot IQR$).
3. `asimetria_curtosis.png`: Comparación visual de asimetría positiva/negativa y tipos de curtosis (leptocúrtica, mesocúrtica y platicúrtica).

---

## 🧭 Tabla de Decisión Rápida

| Escenario en tus datos | Tendencia Central | Dispersión | Detección de Outliers | Por qué |
| :--- | :--- | :--- | :--- | :--- |
| **Distribución simétrica, sin outliers** | Media ($\bar{x}$) | Desviación Estándar ($s$) | $\bar{x} \pm 3s$ (Z-score $> 3$) | Aprovecha la información de cada dato con máxima eficiencia estadística. |
| **Distribución sesgada o con outliers** | Mediana ($\tilde{x}$) | Rango Intercuartílico ($IQR$) | $Q_1 - 1.5 \cdot IQR$ / $Q_3 + 1.5 \cdot IQR$ | Estadísticos robustos; los valores extremos no distorsionan el resumen. |
| **Variables categóricas o discretas** | Moda | Entropía / Frecuencias | Categorías raras ($< 1\%$) | La media y la mediana no tienen sentido sobre etiquetas nominales. |
| **Comparar variables en distintas escalas** | — | Coeficiente de Variación ($CV$) | — | Elimina las unidades (ej. comparar dispersión de salarios en € vs. edad). |

![Tendencia Central y Dispersión](assets/tendencia_dispersion.png)

---

## 1. Medidas de Tendencia Central

### Media Aritmética ($\bar{x}$ / $\mu$)
* **Qué mide:** El centro de gravedad de los datos (suma de todos los valores dividida entre el total de observaciones).
* **Cuándo usarla:** Variables continuas aproximadamente simétricas sin valores atípicos extremos.
* **Limitación crítica:** Tiene un *breakdown point* del 0%—un solo *outlier* tendiendo a infinito arrastra la media hacia el infinito.

$$\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i$$

* **Ejemplo manual:** Tiempos de resolución de 5 tickets de soporte (en minutos): $X = [10, 12, 14, 15, 99]$.

  $$\bar{x} = \frac{10 + 12 + 14 + 15 + 99}{5} = \frac{150}{5} = 30 \text{ min}$$

  *(Nota cómo el ticket atípico de 99 min duplica el promedio respecto a los cuatro primeros).*

```python
import numpy as np

x = np.array([10, 12, 14, 15, 99])
media = np.mean(x)  # 30.0
```

### Mediana ($\tilde{x}$)

* **Qué mide**: El valor central (Percentil 50) que divide la muestra ordenada en dos mitades exactas (50% por debajo, 50% por encima).
* **Cuándo usarla**: Variables con asimetría fuerte (salarios, precios de vivienda, tiempos de respuesta) o presencia de outliers. Tiene un breakdown point del 50%.

$$\tilde{x} = \begin{cases} x_{\left(\frac{n+1}{2}\right)} & \text{si } n \text{ es impar} \\ \frac{1}{2}\left(x_{\left(\frac{n}{2}\right)} + x_{\left(\frac{n}{2}+1\right)}\right) & \text{si } n \text{ es par} \end{cases}$$

* **Ejemplo manual**: Con los mismos tiempos ordenados $X = [10, 12, \mathbf{14}, 15, 99]$ ($n = 5$, impar):

$$\tilde{x} = x_{(3)} = 14 \text{ min}$$

  *(Mucho más representativo del tiempo típico de atención que los 30 min de la media).*


```python
mediana = np.median(x)  # 14.0
```

### Moda ($Mo$)

* **Qué mide**: El valor (o categoría) que aparece con mayor frecuencia en el conjunto de datos.
* **Cuándo usarla**: Variables categóricas nominales, variables discretas o para identificar si una distribución continua es unimodal o multimodal (mezcla de subpoblaciones).

```python
import scipy.stats as stats

moda = stats.mode(x, keepdims=True).mode[0]
```

---

## 2. Medidas de Dispersión

### Varianza ($s^2$ / $\sigma^2$)

* **Qué mide**: El promedio de las desviaciones al cuadrado respecto a la media. Al elevar al cuadrado, penaliza exponencialmente los valores alejados del centro.
* **Por qué se divide por $n - 1$ (Corrección de Bessel)**: Al calcular la varianza de una muestra usando $\bar{x}$ (en lugar de la verdadera media poblacional $\mu$), se subestima ligeramente la dispersión real. Dividir por $n - 1$ grados de libertad produce un estimador insesgado de $\sigma^2$.
* **Limitación**: Sus unidades quedan al cuadrado (ej. $\text{min}^2$, $\text{€}^2$), por lo que no se interpreta directamente en la escala del problema.

$$s^2 = \frac{1}{n - 1} \sum_{i=1}^{n} (x_i - \bar{x})^2 \qquad \left(\text{Poblacional: } \sigma^2 = \frac{1}{N} \sum_{i=1}^{N} (x_i - \mu)^2\right)$$

* **Ejemplo manual**: Para $X = [4, 6, 8, 10, 12]$, la media es $\bar{x} = 8$:

$$s^2 = \frac{(4-8)^2 + (6-8)^2 + (8-8)^2 + (10-8)^2 + (12-8)^2}{5 - 1} = \frac{16 + 4 + 0 + 4 + 16}{4} = \frac{40}{4} = 10$$

```python
x_sim = np.array([4, 6, 8, 10, 12])
var_muestral = np.var(x_sim, ddof=1)     # 10.0 (divide por n - 1)
var_poblacional = np.var(x_sim, ddof=0)  # 8.0  (divide por N)
```

### Desviación Estándar ($s$ / $\sigma$)

* **Qué mide**: La raíz cuadrada de la varianza. Devuelve la dispersión a las mismas unidades originales de la variable.
* **Cuándo usarla**: Junto con la media en distribuciones simétricas.
* **Regla Empírica (68 - 95 - 99.7)**: Si los datos siguen aproximadamente una distribución Normal:
    * ~68.27% cae dentro de $\bar{x} \pm 1s$
    * ~95.45% cae dentro de $\bar{x} \pm 2s$
    * ~99.73% cae dentro de $\bar{x} \pm 3s$

    $$s = \sqrt{s^2} = \sqrt{\frac{1}{n - 1} \sum_{i=1}^{n} (x_i - \bar{x})^2}$$

* **Ejemplo manual**: Continuando con $s^2 = 10$:

$$s = \sqrt{10} \approx 3.16$$

```python
std_muestral = np.std(x_sim, ddof=1)  # 3.162277...
```

### Rango Intercuartílico ($IQR$) y Criterio de Tukey

* **Qué mide**: La amplitud del 50% central de los datos, definido como la diferencia entre el tercer cuartil (Percentil 75) y el primer cuartil (Percentil 25).
* **Cuándo usarlo**: Siempre que acompañes a la mediana o necesites detectar outliers sin asumir normalidad.

$$IQR = Q_3 - Q_1$$

* **Criterio de Tukey para Outliers**:

$$\text{Límite Inferior} = Q_1 - 1.5 \times IQR \qquad \vert{} \qquad \text{Límite Superior} = Q_3 + 1.5 \times IQR$$

  *(Todo punto fuera de estos límites se considera un outlier moderado; fuera de $3 \times IQR$ se considera un outlier extremo).*


* **Ejemplo manual**: Dataset ordenado $X = [10, 12, 14, 15, 18, 20, 22, 65]$:
    * $Q_1 = 13.0$, $Q_3 = 20.5 \implies IQR = 20.5 - 13.0 = 7.5$
    * $\text{Límite Superior} = 20.5 + 1.5(7.5) = 31.75$
    * Como $65 > 31.75$, se marca automáticamente como outlier.

```python
datos = np.array([10, 12, 14, 15, 18, 20, 22, 65])
q1, q3 = np.percentile(datos, [25, 75])
iqr = q3 - q1

lim_inf = q1 - 1.5 * iqr
lim_sup = q3 + 1.5 * iqr
outliers = datos[(datos < lim_inf) | (datos > lim_sup)]  # array([65])
```

### Coeficiente de Variación ($CV$)

* **Qué mide**: La relación entre la desviación estándar y la media. Es una medida adimensional (sin unidades) que suele expresarse en porcentaje.
El coeficiente de variación de Pearson (CV) mide la dispersión relativa de un conjunto de datos respecto a su media aritmética, expresada habitualmente como un porcentaje o proporción. Un valor más bajo indica datos más agrupados y una media más representativa; un valor más alto señala mayor heterogeneidad y menor representatividad del promedio.

* **Reglas prácticas de interpretación**:
    * Regla del 30% (0,3): Un CV igual o inferior al 30% suele indicar un conjunto homogéneo donde la media es representativa; por encima del 30% sugiere mayor dispersión y pérdida de representatividad de la media.
    * Cercano a 0: Los valores están muy concentrados alrededor de la media (baja variabilidad).
    * Cercano o superior a 1 (100%): La dispersión es elevada en relación con el promedio y la media pierde utilidad como resumen central.
* **Cuándo usarlo**: Para comparar la dispersión relativa de dos variables medidas en distintas unidades (ej. peso en kg vs. estatura en cm) o con órdenes de magnitud muy diferentes (ej. volatilidad del precio de una acción de 10 € frente a una de 1,000 €).
* **Precaución**: No lo uses si la media es cercana a $0$ (el cociente explota) ni en escalas de intervalo con cero arbitrario (como grados Celsius).

$$CV = \frac{s}{\vert{}\bar{x}\vert{}} \quad \left(\text{o en porcentaje: } CV\% = \frac{s}{\vert{}\bar{x}\vert{}} \times 100\right)$$

* **Ejemplo práctico**:
    * Variable A (Salarios anuales): 
    $\bar{x}_A = 45,000\text{ €}$, $s_A = 9,000\text{ €} \implies CV_A = \frac{9,000}{45,000} = 0.20 \text{ (20\%)}$
    * Variable B (Edad empleados): 
    $\bar{x}_B = 30\text{ años}$, $s_B = 9\text{ años} \implies CV_B = \frac{9}{30} = 0.30 \text{ (30\%)}$
    * Aunque el salario tiene una desviación estándar numéricamente gigante, la edad tiene mayor dispersión relativa.

```python
cv = np.std(datos, ddof=1) / np.abs(np.mean(datos))
```

---

## 3. Medidas de Forma

### Asimetría (Skewness, $g_1$)

* **Qué mide**: El grado de falta de simetría de una distribución respecto a su media (basado en el tercer momento estandarizado).
* **Cuándo usarla**: Para decidir si necesitas aplicar una transformación (como $\log(x)$, $\sqrt{x}$ o Box-Cox) antes de entrenar modelos lineales o redes neuronales, o para elegir entre media y mediana.
* **Regla práctica de interpretación**:
    * $\vert{}g_1\vert{} < 0.5$: Aproximadamente simétrica ($\text{Media} \approx \text{Mediana}$).
    * $0.5 \le \vert{}g_1\vert{} \le 1.0$: Asimetría moderada.
    * $\vert{}g_1\vert{} > 1.0$: Asimetría fuerte.
        * $g_1 > 0$ (Sesgo positivo / cola derecha): $\text{Moda} < \text{Mediana} < \text{Media}$ (ej. ingresos, duración de llamadas).
        * $g_1 < 0$ (Sesgo negativo / cola izquierda): $\text{Media} < \text{Mediana} < \text{Moda}$ (ej. notas de un examen fácil, edad de jubilación).

        $$g_1 = \frac{\frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^3}{s^3}$$

```python
import scipy.stats as stats

skew = stats.skew(datos, bias=False)  # bias=False aplica corrección muestral
```

### Exceso de Curtosis (Excess Kurtosis, $g_2$)

* **Qué mide**: El peso de las colas y la propensión a producir eventos extremos en comparación con una distribución Normal (basado en el cuarto momento estandarizado).
* **Nota importante**: La curtosis bruta de una distribución Normal es $3$. Por convención (curtosis de Fisher), se resta $3$ para que la Normal sea el punto de referencia en $0$:
    * $g_2 \approx 0$ (Mesocúrtica): Colas equivalentes a la distribución Normal.
    * $g_2 > 0$ (Leptocúrtica): Pico central estrecho y colas pesadas (fat tails). Alta probabilidad de outliers extremos (ej. retornos diarios de bolsa, crisis financieras).
    * $g_2 < 0$ (Platicúrtica): Distribución aplanada con colas ligeras, datos repartidos de forma más uniforme alrededor del centro.

    $$g_2 = \frac{\frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^4}{s^4} - 3$$

```python
excess_kurt = stats.kurtosis(datos, fisher=True, bias=False)  # fisher=True resta 3
```

---

## ⚡ Resumen de Comandos en Pandas (`df.describe()` Extendido)
Cuando haces análisis exploratorio de datos (EDA) en un DataFrame real, puedes obtener todas estas métricas de golpe con una función auxiliar:

```python
import pandas as pd
import scipy.stats as stats


def resumen_descriptivo(df: pd.DataFrame) -> pd.DataFrame:
    num_df = df.select_dtypes(include="number")
    resumen = pd.DataFrame({
        "n": num_df.count(),
        "media": num_df.mean(),
        "mediana": num_df.median(),
        "std": num_df.std(ddof=1),
        "var": num_df.var(ddof=1),
        "iqr": num_df.quantile(0.75) - num_df.quantile(0.25),
        "cv": num_df.std(ddof=1) / num_df.mean().abs(),
        "skewness": num_df.apply(lambda s: stats.skew(s.dropna(), bias=False)),
        "excess_kurtosis": num_df.apply(
            lambda s: stats.kurtosis(s.dropna(), fisher=True, bias=False)
        ),
    })
    return resumen.round(3)
```