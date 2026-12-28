# 01. Estadística Descriptiva y Dispersión (Univariante)

Guía de referencia rápida para resumir, medir la dispersión, detectar *outliers* y evaluar la forma de **una sola variable numérica**.

---

## Script de visualizaciones: `cheatsheets/01_estadistica_descriptiva/plots.py`
Este script crea automáticamente la subcarpeta assets/ y genera 4 figuras de alta resolución que ilustran cada sección del documento:
1. `tendencia_dispersion.png`: Comparación entre una distribución simétrica y una asimétrica con outliers (mostrando Media, Mediana, $\pm 1s$, $IQR$ y valores atípicos).
2. `regla_empirica_iqr.png`: Anatomía de la regla empírica ($68\% - 95\% - 99.7\%$) frente a la detección no paramétrica de outliers de Tukey ($Q_1 - 1.5 \cdot IQR$ y $Q_3 + 1.5 \cdot IQR$).
3. `asimetria_curtosis.png`: Comparación visual de asimetría positiva/negativa y tipos de curtosis (leptocúrtica, mesocúrtica y platicúrtica).
4. `transformaciones_escalado.png`: Efecto visual sobre una variable asimétrica al aplicar tipificación (*Z-score*), transformación logarítmica y Box-Cox frente a los datos originales. 

---

## 🧭 Tabla de Decisión Rápida

| Escenario en tus datos | Tendencia Central | Dispersión | Detección de Outliers | Por qué |
| :--- | :--- | :--- | :--- | :--- |
| **Distribución simétrica, sin outliers** | Media ($\bar{x}$) | Desviación Estándar ($s$) | $\bar{x} \pm 3s$ (Z-score $> 3$) | Aprovecha la información de cada dato con máxima eficiencia estadística. |
| **Distribución sesgada o con outliers** | Mediana ($\tilde{x}$) | Rango Intercuartílico ($IQR$) | $Q_1 - 1.5 \cdot IQR$ / $Q_3 + 1.5 \cdot IQR$ | Estadísticos robustos; los valores extremos no distorsionan el resumen. |
| **Variables categóricas o discretas** | Moda | Entropía / Frecuencias | Categorías raras ($< 1\%$) | La media y la mediana no tienen sentido sobre etiquetas nominales. |
| **Comparar variables en distintas escalas** | — | Coeficiente de Variación ($CV$) | — | Elimina las unidades (ej. comparar dispersión de salarios en € vs. edad). |

---

## 1. Medidas de Tendencia Central

![Tendencia Central y Dispersión](assets/tendencia_dispersion.png)

### Media Aritmética ($\bar{x}$ / $\mu$)
* **Qué mide:** El centro de gravedad de los datos (suma de todos los valores dividida entre el total de observaciones).
* **Cuándo usarla:** Variables cuantitativas continuas aproximadamente simétricas sin valores atípicos extremos.
* **Cómo interpretarla:** Es el punto de equilibrio de la distribución.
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
* **Cuándo usarla**: Variables con asimetría fuerte (salarios, precios de vivienda, tiempos de respuesta) o presencia de outliers.
* **Cómo interpretarla**: El 50% de las observaciones son menores o iguales a $\tilde{x}$ y el otro 50% son mayores o iguales. Tiene un breakdown point del 50% (es inmune a valores extremos).

$$\tilde{x} = \begin{cases} x_{\left(\frac{n+1}{2}\right)} & \text{si } n \text{ es impar} \\ \frac{1}{2}\left(x_{\left(\frac{n}{2}\right)} + x_{\left(\frac{n}{2}+1\right)}\right) & \text{si } n \text{ es par} \end{cases}$$

* **Ejemplo manual**: Con los mismos tiempos ordenados $X = [10, 12, \mathbf{14}, 15, 99]$ ($n = 5$, impar):

$$\tilde{x} = x_{(3)} = 14 \text{ min}$$

  *(Mucho más representativo del tiempo típico de atención que los 30 min de la media).*


```python
mediana = np.median(x)  # 14.0
```

### Moda ($Mo$)

* **Qué mide**: El valor (o categoría) que aparece con mayor frecuencia en el conjunto de datos.
* **Cuándo usarla**: Variables cualitativas (categóricas) nominales, variables discretas o para identificar si una distribución continua es unimodal o multimodal (mezcla de subpoblaciones).
* **Cómo interpretarla**: Es el pico más alto en un histograma o gráfico de barras.

```python
import scipy.stats as stats

moda = stats.mode(x, keepdims=True).mode[0]
```

---

## 2. Medidas de Posición (Cuantiles)

- **Para qué sirven**: Ubican la posición relativa de un dato dentro de una distribución ordenada de menor a mayor (si un valor es típico, inusualmente bajo o inusualmente alto).
- **Cuándo usarlas**: En variables cuantitativas para segmentar poblaciones, construir boxplots o aplicar recortes (clipping).
- **Tipos principales**:
  - Cuartiles ($Q_1, Q_2, Q_3$): Dividen los datos ordenados en 4 partes iguales del 25% ($Q_2 = \text{Mediana}$).
  - Deciles ($D_1, \dots, D_9$): Dividen los datos ordenados en 10 partes iguales del 10%.
  - Percentiles ($P_1, \dots, P_{99}$): Dividen los datos ordenados en 100 partes iguales del 1%.

$$\text{Posición del Percentil } k: \quad L_k = \frac{k}{100}(n + 1)$$

- **Ejemplo manual**: Sea la muestra ordenada de tiempos de respuesta (en segundos) con $n = 9$ observaciones:

$$X = [10, 12, 15, 18, 20, 22, 25, 30, 90]$$

  - **Cuartiles** ($L_q = \frac{q}{4}(n + 1)$):
    - **Primer Cuartil ($Q_1 = P_{25}$):** Posición $L_{25} = \frac{1}{4}(9 + 1) = 2.5$ (punto medio entre el 2.º valor $x_{(2)} = 12$ y el 3.º valor $x_{(3)} = 15$):

    $$Q_1 = 12 + 0.5 \times (15 - 12) = 13.5\text{ s}$$

    - **Segundo Cuartil** ($Q_2 = P_{50} = \text{Mediana}$): Posición $L_{50} = \frac{2}{4}(9 + 1) = 5 \implies Q_2 = x_{(5)} = 20\text{ s}$.
    
    - **Tercer Cuartil** ($Q_3 = P_{75}$): Posición $L_{75} = \frac{3}{4}(9 + 1) = 7.5$ (punto medio entre $x_{(7)} = 25$ y $x_{(8)} = 30$):


$$Q_3 = 25 + 0.5 \times (30 - 25) = 27.5\text{ s}$$

  - **Deciles** ($L_d = \frac{d}{10}(n + 1)$):
    - **Cuarto Decil ($D_4 = P_{40}$):** Posición $L_{40} = \frac{4}{10}(9 + 1) = 4 \implies D_4 = x_{(4)} = 18\text{ s}$ (el 40% de los datos es $\le 18\text{ s}$).
    - **Octavo Decil ($D_8 = P_{80}$):** Posición $L_{80} = \frac{8}{10}(9 + 1) = 8 \implies D_8 = x_{(8)} = 30\text{ s}$ (el 80% de los datos es $\le 30\text{ s}$).

  - **Percentiles** ($L_k = \frac{k}{100}(n + 1)$):
    - **Percentil 90 ($P_{90}$):** Posición $L_{90} = \frac{90}{100}(9 + 1) = 9 \implies P_{90} = x_{(9)} = 90\text{ s}$ (el 90% de las peticiones tarda $90\text{ s}$ o menos).

```python
import numpy as np

x = np.array([10, 12, 15, 18, 20, 22, 25, 30, 90])

cuartiles = np.percentile(x, [25, 50, 75])          # [15., 20., 25.] (interpolación lineal estándar)
deciles = np.percentile(x, np.arange(10, 100, 10))  # D1 a D9
p90 = np.percentile(x, 90)                          # 42.0 (método linear) / 90.0 (method="weibull")
```

---

## 3. Medidas de Dispersión

![Regla Empírica vs Criterio de Tukey](assets/regla_empirica_iqr.png)

### Rango ($R$) y Rango Estandarizado ($R_{\text{est}}$)

- **Para qué sirven**: Miden la amplitud total entre el extremo inferior y el superior de la muestra. El rango estandarizado relativiza esa amplitud dividiéndola por el punto medio (rango medio) para permitir comparaciones entre variables con distintas escalas.
- **Cuándo usarlos**: Como chequeo rápido de límites mínimos y máximos (detección de errores de captura o sensores fuera de rango). Son extremadamente sensibles a *outliers*.
- **Cómo interpretarlos**: Un rango amplio indica gran separación entre los extremos, aunque no dice nada sobre cómo se distribuyen los datos intermedios. Un $R_{\text{est}}$ alto señala que la amplitud total es grande en proporción al centro de los extremos.

$$R = x_{\max} - x_{\min}$$

$$R_{\text{est}} = \frac{x_{\max} - x_{\min}}{\frac{x_{\max} + x_{\min}}{2}}$$

- **Ejemplo manual**: Sea la muestra de tiempos de resolución $X = [10, 12, 14, 15, 99]$ (en minutos):
  - **Rango ($R$):** $x_{\min} = 10$, $x_{\max} = 99$

$$R = 99 - 10 = 89\text{ min}$$

  - **Rango Estandarizado ($R_{\text{est}}$):** El punto medio de los extremos es $\frac{99 + 10}{2} = 54.5$:

$$R_{\text{est}} = \frac{89}{54.5} \approx 1.633 \quad (163.3\%)$$

  - **Qué significa ese 163.3%:** La amplitud entre los extremos ($89\text{ min}$) equivale a $1.633$ veces el punto medio de los extremos ($54.5\text{ min}$).
    - Si $R_{\text{est}} = 0$ (0%): Todos los datos son idénticos ($x_{\max} = x_{\min}$); no hay dispersión.
    - Si $R_{\text{est}} < 1$ (< 100%): La amplitud total entre los extremos es menor que su valor central. Por ejemplo, en el grupo sin el outlier $[10, 12, 14, 15]$, el rango es $5$, el punto medio es $12.5$, y $R_{\text{est}} = \frac{5}{12.5} = 0.40$ (40%): la variación total representa apenas un 40% del valor central.
    - Si $R_{\text{est}} > 1$ (> 100%): La distancia de punta a punta supera al propio punto medio de los extremos. En variables estrictamente positivas ($x > 0$), $R_{\text{est}}$ siempre está acotado entre 0 y 2 (0% y 200%), acercándose al 200% cuando el máximo es gigantesco comparado con el mínimo (exactamente lo que pasa con el outlier de 99 frente a 10).

  *(Nota cómo el único outlier de 99 min infla el rango a 89 min; sin ese valor extremo, en $[10, 12, 14, 15]$, el rango sería apenas $15 - 10 = 5\text{ min}$).*

```python
import numpy as np

x = np.array([10, 12, 14, 15, 99])
rango = np.ptp(x)  # Peak-to-peak: max(x) - min(x) -> 89
rango_est = rango / ((np.max(x) + np.min(x)) / 2)  # 1.633027...
```


### Varianza ($s^2$ / $\sigma^2$)

* **Qué mide**: El promedio de las desviaciones al cuadrado respecto a la media. Al elevar al cuadrado, penaliza exponencialmente los valores alejados del centro.
* **Para qué sirve**: Mide la dispersión promedio de los datos alrededor de su media, elevando las diferencias al cuadrado para evitar que los signos positivos y negativos se cancelen y para penalizar desviaciones grandes.
* **Cuándo usarla**: Como insumo matemático fundamental para modelos estadísticos, ANOVA, regresión y análisis de componentes principales (PCA).
* **Por qué se divide por $n - 1$ (Corrección de Bessel)**: Al calcular la varianza de una muestra usando $\bar{x}$ (en lugar de la verdadera media poblacional $\mu$), se subestima ligeramente la dispersión real. Dividir por $n - 1$ grados de libertad produce un estimador insesgado de $\sigma^2$.
* **Limitación**: Sus unidades quedan al cuadrado (ej. $\text{min}^2$, $\text{€}^2$), por lo que no se interpreta directamente en la escala del problema.
* **Cómo interpretarla**: A mayor varianza, más dispersos están los datos. Como está en unidades al cuadrado (ej. $\text{min}^2$


$$s^2 = \frac{1}{n - 1} \sum_{i=1}^{n} (x_i - \bar{x})^2$$

$$\sigma^2 = \frac{1}{N} \sum_{i=1}^{N} (x_i - \mu)^2 \quad \text{(Poblacional)}$$


* **Ejemplo manual**: Para $X = [4, 6, 8, 10, 12]$, la media es $\bar{x} = 8$:

$$s^2 = \frac{(4-8)^2 + (6-8)^2 + (8-8)^2 + (10-8)^2 + (12-8)^2}{5 - 1} = \frac{16 + 4 + 0 + 4 + 16}{4} = \frac{40}{4} = 10$$

- **Conclusión práctica:** La dispersión cuadrática media alrededor de los $8\text{ min}$ es de $10\text{ min}^2$. Para llevar esa conclusión a minutos reales interpretables, aplicamos $\sqrt{10} \approx 3.16\text{ min}$ (desviación estándar).

```python
x_sim = np.array([4, 6, 8, 10, 12])
var_muestral = np.var(x_sim, ddof=1)     # 10.0 (divide por n - 1)
var_poblacional = np.var(x_sim, ddof=0)  # 8.0  (divide por N)
```

### Desviación Estándar ($s$ / $\sigma$)

- **Qué mide**: La raíz cuadrada de la varianza.
- **Para qué sirve**: Devuelve la dispersión a las **mismas unidades originales** de la variable, indicando cuánto se alejan en promedio los datos respecto a la media.
- **Cuándo usarla**: Junto con la media en distribuciones aproximadamente simétricas sin *outliers* extremos.
- **Cómo interpretarla y a qué conclusión llegar**:
  - **Es el margen de variación habitual:** Si $\bar{x} = 8\text{ min}$ y $s = 3.16\text{ min}$, concluyes que lo normal no es que tarden exactamente $8\text{ min}$, sino que fluctúen habitualmente entre $\bar{x} - s$ ($4.84\text{ min}$) y $\bar{x} + s$ ($11.16\text{ min}$).
  - **Mide previsibilidad:** Una $s$ pequeña indica un proceso estable y homogéneo (la media representa bien al grupo); una $s$ grande indica alta volatilidad (la media por sí sola engaña).
  - **Regla Empírica (68 - 95 - 99.7):** Si los datos siguen aproximadamente una distribución Normal:
    - ~**68.27%** cae dentro de $\bar{x} \pm 1s$ (comportamiento típico).
    - ~**95.45%** cae dentro de $\bar{x} \pm 2s$ (fuera de aquí ya es un caso inusual).
    - ~**99.73%** cae dentro de $\bar{x} \pm 3s$ (fuera de aquí es un *outlier* extremo).

    $$s = \sqrt{s^2} = \sqrt{\frac{1}{n - 1} \sum_{i=1}^{n} (x_i - \bar{x})^2}$$


- **Ejemplo manual**: Continuando con $X = [4, 6, 8, 10, 12]$ ($\bar{x} = 8\text{ min}$ y $s^2 = 10\text{ min}^2$):

$$s = \sqrt{10} \approx 3.16\text{ min}$$

- **Conclusión práctica:** Los tiempos se desvían en promedio unos $3.16\text{ min}$ respecto a la media de $8\text{ min}$ (rango habitual: $[4.84,\ 11.16]\text{ min}$).

```python
std_muestral = np.std(x_sim, ddof=1)  # 3.162277...
```

### Rango Intercuartílico ($IQR$) y Criterio de Tukey

* **Para qué sirve**: Mide la dispersión del 50% central de los datos y permite detectar outliers de forma robusta sin asumir normalidad.
Se define como la diferencia entre el tercer cuartil (Percentil 75) y el primer cuartil (Percentil 25).
* **Cuándo usarlo**: Siempre que acompañes a la mediana o trabajes con variables asimétricas (necesites detectar outliers sin asumir normalidad).
* **Cómo interpretarlo**: Es el rango donde vive la "mitad típica" de los datos. Por lo tanto, un $IQR$ estrecho indica alta concentración alrededor de la mediana, por lo que los datos son muy consistentes y con muy pocos *outliers* aislados. 
En un boxplot, define la altura de la caja y los bigotes límite de Tukey, de manera que los bigotes se extienden hasta el **último dato real** que no supere los límites de Tukey:

$$IQR = Q_3 - Q_1$$

* **Criterio de Tukey para Outliers**:

$$\text{Límite Inferior} = Q_1 - 1.5 \times IQR \qquad \vert{} \qquad \text{Límite Superior} = Q_3 + 1.5 \times IQR$$

  *(Todo punto fuera de estos límites se considera un outlier moderado; fuera de $3 \times IQR$ se considera un outlier extremo).*


* **Ejemplo manual**: Dataset ordenado $X = [10, 12, 14, 15, 18, 20, 22, 65]$:
    * $Q_1 = 13.0$, $Q_3 = 20.5 \implies IQR = 20.5 - 13.0 = 7.5$
    * $\text{Límite Superior} = 20.5 + 1.5(7.5) = 31.75$
    * **Conclusión práctica:** El 50% central de las observaciones varía dentro de una franja de $7.5$ unidades. Cualquier valor por encima de $31.75$ es anómalo, por lo que $65$ se etiqueta automáticamente como **outlier** (y el bigote superior del *boxplot* se detendrá en $22$, que es el último dato válido dentro del límite).

```python
datos = np.array([10, 12, 14, 15, 18, 20, 22, 65])
q1, q3 = np.percentile(datos, [25, 75])
iqr = q3 - q1

lim_inf = q1 - 1.5 * iqr
lim_sup = q3 + 1.5 * iqr
outliers = datos[(datos < lim_inf) | (datos > lim_sup)]  # array([65])
```

### Coeficiente de Variación ($CV$)

- **Para qué sirve**: Relativiza la desviación estándar respecto a la media, eliminando las unidades de medida. Mide la dispersión relativa de un conjunto de datos respecto a su media aritmética, expresada como proporción o porcentaje.
- **Cuándo usarlo**: Para comparar la dispersión relativa de variables medidas en distintas unidades (ej. peso en kg vs. estatura en cm) o con órdenes de magnitud muy diferentes (las variables con media alta suelen tener desviaciones estándar numéricamente mayores). **No usar** si $\bar{x} \approx 0$ ni en escalas de intervalo con cero arbitrario (como grados Celsius).
- **Cómo interpretarlo**: Indica cuántas veces representa la desviación estándar respecto a la media:
  - **Regla del 30% (0.30):** Un $CV \le 0.30$ indica un conjunto homogéneo donde la media es representativa; por encima de $0.30$ sugiere alta heterogeneidad.
  - **Cercano a 0:** Datos muy concentrados alrededor de la media.
  - **Cercano o superior a 1 (100%):** Dispersión muy elevada; la media pierde utilidad como resumen central.

$$CV = \frac{s}{\lvert \bar{x} \rvert} \qquad \text{o en porcentaje:} \qquad CV\% = \frac{s}{\lvert \bar{x} \rvert} \times 100$$

- **Ejemplo práctico**:
  - Variable A (Salarios anuales): $\bar{x}_A = 45,000\text{ EUR}$, $s_A = 9,000\text{ EUR} \implies CV_A = \frac{9,000}{45,000} = 0.20$ (20%)
  - Variable B (Edad empleados): $\bar{x}_B = 30\text{ años}$, $s_B = 9\text{ años} \implies CV_B = \frac{9}{30} = 0.30$ (30%)
  - Aunque el salario tiene una desviación estándar numéricamente gigante, la edad tiene mayor dispersión relativa.


```python
cv = np.std(datos, ddof=1) / np.abs(np.mean(datos))
```

---

## 4. Medidas de Forma

![Asimetría y Curtosis](assets/asimetria_curtosis.png)

### Asimetría (Skewness, $g_1$)

* **Para qué sirve**: Evalúa si los datos se reparten simétricamente a ambos lados de la media o si existe una cola alargada hacia un extremo.
* **Cuándo usarla**: Para decidir si necesitas aplicar una transformación (como $\log(x)$, $\sqrt{x}$ o Box-Cox) antes de entrenar modelos lineales o redes neuronales, o para elegir entre media y mediana.
* **Regla práctica de interpretación**:
    * $\vert{}g_1\vert{} < 0.5$: Aproximadamente simétrica ($\text{Media} \approx \text{Mediana}$). $\rightarrow$ La media es fiable.
    * $0.5 \le \vert{}g_1\vert{} \le 1.0$: Asimetría moderada $\rightarrow$ Conviene reportar mediana e $IQR$ junto a la media.
    * $\vert{}g_1\vert{} > 1.0$: Asimetría fuerte $\rightarrow$ La media está severamente distorsionada; usa mediana/$IQR$ y transforma la variable antes de modelar.
        * $g_1 > 0$ (Sesgo positivo / cola derecha): $\text{Moda} < \text{Mediana} < \text{Media}$ $\rightarrow$ La mayoría de los datos se concentra en valores bajos, pero hay unos pocos valores extremos muy altos (ej. ingresos, duración de llamadas).
        * $g_1 < 0$ (Sesgo negativo / cola izquierda): $\text{Media} < \text{Mediana} < \text{Moda}$ $\rightarrow$ La mayoría de los datos se concentra en valores altos, con una cola hacia valores muy bajos (ej. notas de un examen fácil, edad de jubilación).

        $$g_1 = \frac{\frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^3}{s^3}$$

- **Ejemplo manual**: Con los tiempos de resolución $X = [10, 12, 14, 15, 99]$ ($n = 5$), sabemos que $\bar{x} = 30\text{ min}$ y la desviación estándar muestral es $s \approx 38.62\text{ min}$:

  - **Cálculo de la desviación estándar**:
    - *Desviaciones al cuadrado* $(x_i - \bar{x})^2$:
      - $(10 - 30)^2 = (-20)^2 = 400$
      - $(12 - 30)^2 = (-18)^2 = 324$
      - $(14 - 30)^2 = (-16)^2 = 256$
      - $(15 - 30)^2 = (-15)^2 = 225$
      - $(99 - 30)^2 = (+69)^2 = 4,761$

    - *Suma, varianza y desviación estándar muestral* ($n - 1 = 4$):
    
      $$s^2 = \frac{400 + 324 + 256 + 225 + 4,761}{4} = \frac{5,966}{4} = 1,491.5$$
      
      $$s = \sqrt{1,491.5} \approx 38.62\text{ min}$$

  - **Cálculo de la asimetría**:
    - *Desviaciones al cubo* $(x_i - \bar{x})^3$:
      - $(10 - 30)^3 = (-20)^3 = -8,000$
      - $(12 - 30)^3 = (-18)^3 = -5,832$
      - $(14 - 30)^3 = (-16)^3 = -4,096$
      - $(15 - 30)^3 = (-15)^3 = -3,375$
      - $(99 - 30)^3 = (+69)^3 = +328,509$

    - *Suma y cálculo de $g_1$*: 
    $\sum (x_i - \bar{x})^3 = 307,206$

    $$g_1 = \frac{\frac{307,206}{5}}{(38.62)^3} = \frac{61,441.2}{57,601.7} \approx +1.07$$

    *(Nota: `scipy.stats.skew(datos, bias=False)` aplica el factor de corrección muestral $\frac{\sqrt{n(n-1)}}{n-2}$, devolviendo $\approx +2.22$, lo que refuerza aún más la misma conclusión).*

  - **Conclusión práctica**: Como $g_1 > +1.0$, la distribución presenta una **asimetría positiva fuerte** (cola larga a la derecha). Concluyes que el promedio ($30\text{ min}$) es engañoso por culpa de los tickets extremos, que debes usar la **mediana ($14\text{ min}$)** para describir el servicio habitual y que, si vas a usar esta variable en un modelo lineal, necesitas aplicarle una transformación logarítmica o Box-Cox.

```python
import numpy as np
import scipy.stats as stats

datos = np.array([10, 12, 14, 15, 99])
skew_muestral = stats.skew(datos, bias=False)  # 2.224 (corregido por sesgo muestral)
skew_sesgado = stats.skew(datos, bias=True)    # 1.494 (fórmula directa con s poblacional)
```

### Exceso de Curtosis (Excess Kurtosis, $g_2$)

* **Para qué sirve**: Mide la concentración de datos en el centro y el peso de las colas (propensión a generar outliers) respecto a una distribución Normal (cuya curtosis bruta es 3).
* **Cuándo usarla**: En análisis de riesgo, finanzas y diagnóstico de residuos para detectar colas pesadas.
* **Regla práctica de interpretación**: La curtosis bruta de una distribución Normal es $3$. Por convención (curtosis de Fisher), se resta $3$ para que la Normal sea el punto de referencia en $0$:
    * $g_2 \approx 0$ (Mesocúrtica): Colas equivalentes a la distribución Normal (frecuencia estándar de valores extremos)..
    * $g_2 > 0$ (Leptocúrtica): Pico central estrecho y colas pesadas (fat tails). Alta probabilidad de outliers extremos (ej. retornos diarios de bolsa, crisis financieras, tiempos de caída de servidores).
    * $g_2 < 0$ (Platicúrtica): Distribución aplanada con colas ligeras, datos repartidos de forma más uniforme alrededor del centro, y menos extremos que una Normal.

    $$g_2 = \frac{\frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^4}{s^4} - 3$$


- **Ejemplo manual**: Con los mismos tiempos de resolución $X = [10, 12, 14, 15, 99]$ ($n = 5$), donde $\bar{x} = 30\text{ min}$, $s^2 = 1,491.5$ y $s \approx 38.62\text{ min}$ (por lo que $s^4 = (s^2)^2 = (1,491.5)^2 \approx 2,224,572$)
  - **Desviaciones a la cuarta** $(x_i - \bar{x})^4$:
    - $(10 - 30)^4 = (-20)^4 = 160,000$
    - $(12 - 30)^4 = (-18)^4 = 104,976$
    - $(14 - 30)^4 = (-16)^4 = 65,536$
    - $(15 - 30)^4 = (-15)^4 = 50,625$
    - $(99 - 30)^4 = (+69)^4 = 22,667,121$

  - **Suma y cálculo de $g_2$**: $\sum (x_i - \bar{x})^4 = 23,048,258$

  $$g_2 = \frac{\frac{23,048,258}{5}}{2,224,572} - 3 = \frac{4,609,651.6}{2,224,572} - 3 \approx 2.07 - 3 = -0.93$$

  *(Nota técnica: en muestras muy pequeñas como $n = 5$, usar $s^4$ con $n - 1$ en el denominador de la fórmula de libro subestima el pico; al usar la varianza poblacional $\sigma^4$ en el denominador, `bias=True` da $+0.24$, y con la corrección insesgada de Fisher para muestras pequeñas, `scipy` con `bias=False` devuelve $+4.96$).*

- **Conclusión práctica**: En muestras pequeñas la curtosis es muy sensible al tamaño muestral, pero el resultado insesgado ($g_2 > 0$, leptocúrtica) confirma que **un solo evento extremo ($99\text{ min}$) domina más del 98% de la suma a la cuarta potencia**, alertando de colas pesadas donde no se debe asumir normalidad.

```python
import numpy as np
import scipy.stats as stats

datos = np.array([10, 12, 14, 15, 99])
excess_kurt_muestral = stats.kurtosis(datos, fisher=True, bias=False)  # 4.959 (insesgado)
excess_kurt_sesgado = stats.kurtosis(datos, fisher=True, bias=True)    # 0.243 (con σ⁴)
```

---

## 5. Escalado y Transformaciones

![Transformaciones y Escalado](assets/transformaciones_escalado.png)

| Técnica | Para qué sirve | Cuándo usarla | Cómo interpretarlo | Fórmula |
| :--- | :--- | :--- | :--- | :--- |
| **Tipificación (Z-score)** | Centra la variable en $\mu = 0$ y $\sigma = 1$. **No cambia la forma** de la distribución. | Antes de algoritmos basados en distancias o gradientes (KNN, SVM, PCA, Regresión regularizada). | Indica a cuántas desviaciones estándar está cada dato de la media ($z = 0$ es el promedio; $\lvert z \rvert > 3$ es extremo). | $z = \frac{x - \bar{x}}{s}$ |
| **Escalado Min-Max** | Re-escala todos los valores linealmente al rango fijo $[0, 1]$. Muy sensible a *outliers*. | Redes neuronales, procesamiento de imágenes o variables acotadas sin valores atípicos extremos. | $0$ representa el mínimo histórico de la muestra y $1$ el máximo; $0.5$ es el punto medio exacto. | $x_{\text{norm}} = \frac{x - x_{\min}}{x_{\max} - x_{\min}}$ |
| **Clipping (Recorte)** | Limita los valores extremos fijando un suelo y un techo (ej. Percentil 1 y Percentil 99). | Cuando hay *outliers* reales que distorsionan el entrenamiento pero no quieres eliminar filas. | Todos los valores por debajo del suelo o encima del techo quedan "topados" en el límite elegido. | $x_{\text{clip}} = \min(\max(x, P_{01}), P_{99})$ |
| **Logarítmica (log)** | Comprime la cola derecha de distribuciones exponenciales o muy sesgadas positivamente. | Salarios, precios, conteos, poblaciones ($x > 0$). | Diferencias iguales en la escala logarítmica equivalen a **cambios porcentuales (multiplicativos)** constantes en la escala original. | $x_{\log} = \ln(x)$ |
| **Box-Cox** | Encuentra el exponente $\lambda$ óptimo para acercar una variable positiva ($x > 0$) a una Normal. | Cuando necesitas cumplir normalidad en modelos paramétricos y el logaritmo no basta. | $\lambda = 1$ deja los datos sin cambios; $\lambda = 0.5$ equivale a $\sqrt{x}$; $\lambda = 0$ equivale a $\ln(x)$. | $x^{(\lambda)} = \frac{x^\lambda - 1}{\lambda} \ (\lambda \neq 0), \ \ln(x) \ (\lambda = 0)$ |

- **Ejemplo comparativo sobre el mismo vector con *outlier*** ($X = [10, 12, 14, 15, 99]$, donde $\bar{x} = 30$, $s \approx 38.62$, $x_{\min} = 10$, $x_{\max} = 99$):
  - **Z-score:** $Z = [-0.52, -0.47, -0.41, -0.39, +1.79]$ $\rightarrow$ Mantiene la distancia relativa del *outlier* ($+1.79s$ a la derecha), solo cambia el centro y la escala.
  - **Min-Max:** $X_{\text{norm}} = [0.00, 0.02, 0.04, 0.06, 1.00]$ $\rightarrow$ El *outlier* ($99 \to 1.00$) aplasta a todos los valores normales en el rango $[0.00, 0.06]$.
  - **Clipping ($P_{10} = 10.8$, $P_{90} = 65.4$):** $X_{\text{clip}} = [10.8, 12.0, 14.0, 15.0, 65.4]$ $\rightarrow$ Frena el extremo superior sin eliminar la fila ni alterar los valores centrales.
  - **Logarítmica ($\ln(x)$):** $X_{\log} = [2.30, 2.48, 2.64, 2.71, 4.60]$ $\rightarrow$ Reduce drásticamente la brecha entre el grupo normal ($\sim 2.5$) y el extremo ($4.60$).
  - **Box-Cox ($\lambda \approx -0.71$):** $X_{\text{bc}} = [1.13, 1.17, 1.19, 1.20, 1.35]$ $\rightarrow$ Comprime aún más la cola derecha para aproximar simetría.

```python
import numpy as np
import scipy.stats as stats
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# 1. Z-score (Tipificación)
z_scores = (datos - np.mean(datos)) / np.std(datos, ddof=1)
# En pipelines de ML (evita data leakage entre train y test):
# scaler = StandardScaler().fit(X_train); X_test_scaled = scaler.transform(X_test)

# 2. Escalado Min-Max [0, 1]
minmax = (datos - np.min(datos)) / (np.max(datos) - np.min(datos))
# En pipelines de ML:
# minmax_scaler = MinMaxScaler().fit(X_train); X_test_mm = minmax_scaler.transform(X_test)

# 3. Clipping por percentiles 5 y 95
p05, p95 = np.percentile(datos, [5, 95])
datos_clipped = np.clip(datos, p05, p95)

# 4. Transformación Logarítmica (requiere x > 0)
datos_log = np.log(datos)

# 5. Transformación Box-Cox (requiere x > 0)
datos_boxcox, lambda_optimo = stats.boxcox(datos)
```
---

## ⚡ Resumen de Comandos en Pandas (`df.describe()` Extendido)

Cuando haces análisis exploratorio de datos (EDA) en un DataFrame real, puedes obtener todas estas métricas y el conteo de *outliers* de Tukey de golpe con esta función auxiliar:

```python
import numpy as np
import pandas as pd
import scipy.stats as stats


def resumen_descriptivo(df: pd.DataFrame) -> pd.DataFrame:
    num_df = df.select_dtypes(include="number")
    min_val = num_df.min()
    max_val = num_df.max()
    q1 = num_df.quantile(0.25)
    q3 = num_df.quantile(0.75)
    iqr = q3 - q1
    rango = max_val - min_val

    lim_inf = q1 - 1.5 * iqr
    lim_sup = q3 + 1.5 * iqr
    outliers = ((num_df < lim_inf) | (num_df > lim_sup)).sum()

    def _moda_segura(s: pd.Series):
        clean = s.dropna()
        return stats.mode(clean, keepdims=True).mode[0] if not clean.empty else np.nan

    resumen = pd.DataFrame({
        "n": num_df.count(),
        "media": num_df.mean(),
        "mediana": num_df.median(),
        "moda": num_df.apply(_moda_segura),
        "min": min_val,
        "q1_25%": q1,
        "q3_75%": q3,
        "p95": num_df.quantile(0.95),
        "max": max_val,
        "rango": rango,
        "rango_est": rango / ((max_val + min_val) / 2).replace(0, np.nan),
        "var": num_df.var(ddof=1),
        "std": num_df.std(ddof=1),
        "iqr": iqr,
        "outliers_tukey": outliers,
        "cv": num_df.std(ddof=1) / num_df.mean().abs().replace(0, np.nan),
        "skewness": num_df.apply(lambda s: stats.skew(s.dropna(), bias=False)),
        "excess_kurtosis": num_df.apply(
            lambda s: stats.kurtosis(s.dropna(), fisher=True, bias=False)
        ),
    })
    return resumen.round(3)
```

---

## 🎨 Regenerar Visualizaciones

Para generar o actualizar las imágenes de la carpeta `assets/`, ejecuta desde la raíz del repositorio:

```bash
python 05_cheatsheets/01_estadistica_descriptiva/plots.py
```