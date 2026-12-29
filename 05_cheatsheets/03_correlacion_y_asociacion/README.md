# 03. Correlación y Asociación (EDA Bivariante)

Guía de referencia rápida para medir, visualizar e interpretar la relación entre **dos variables** según su tipo de dato: **Cualitativa vs. Cualitativa**, **Cuantitativa vs. Cuantitativa** y **Cualitativa vs. Cuantitativa**. Es el puente directo entre la estadística descriptiva y la selección de variables (*feature selection*) antes de modelar.

---

## Script de visualizaciones: `cheatsheets/03_correlacion_y_asociacion/plots.py`
Este script crea automáticamente la subcarpeta `assets/` y genera 3 figuras de alta resolución que ilustran cada cruce del análisis bivariante:
1. `asociacion_cualitativa.png`: Mapa de calor de frecuencias observadas frente a porcentajes condicionales por fila en una tabla de contingencia.
2. `correlacion_cuantitativa.png`: Comparación visual de relación lineal (Pearson), monótona no lineal (Spearman / Kendall) y relación no monótona (cuadrática, donde los tres coeficientes dan cerca de 0).
3. `asociacion_mixta_eta.png`: *Boxplots* agrupados y curvas de densidad superpuestas ilustrando un caso de bajo $\eta^2$ (categorías solapadas) frente a uno de alto $\eta^2$ (categorías bien separadas).

---

## 🧭 Tabla de Decisión Rápida

| Cruce de variables | Métrica principal | Rango | Cuándo usarla |
| :--- | :--- | :---: | :--- |
| **Cualitativa vs. Cualitativa** | **Tablas de contingencia + $V$ de Cramér** | $[0, 1]$ | Medir fuerza de asociación entre dos categorías (ej. `plan` vs. `churn`) sin importar el tamaño de la tabla. |
| **Cuantitativa vs. Cuantitativa (lineal)** | **Pearson ($r$)** | $[-1, 1]$ | Relaciones lineales, sin *outliers* extremos y con dispersión homogénea. |
| **Cuantitativa vs. Cuantitativa (monótona)** | **Spearman ($\rho$)** | $[-1, 1]$ | Relaciones monótonas (no necesariamente rectas), variables ordinales o presencia de *outliers*. |
| **Cuantitativa vs. Cuantitativa (rangos/empates)** | **Kendall ($\tau$)** | $[-1, 1]$ | Muestras pequeñas o datos ordinales con muchos empates (*ties*); más robusto que Spearman en esos casos. |
| **Cualitativa vs. Cuantitativa** | **Eta ($\eta$) y Eta-cuadrado ($\eta^2$)** | $[0, 1]$ | Cuantificar qué proporción de la varianza de una variable numérica queda explicada por una variable categórica. |

> **Regla de oro del EDA bivariante:** Una correlación o asociación fuerte **no implica causalidad**. Siempre grafica tus datos antes de confiar en un solo número (un coeficiente $r = 0$ no descarta relaciones en forma de "U", como $y = x^2$).

---

## 1. Cualitativa vs. Cualitativa (Tablas de Contingencia y $V$ de Cramér)

- **Para qué sirve**: Resumir el conteo conjunto de dos variables categóricas en una **tabla de contingencia** (frecuencias absolutas y porcentajes condicionales por fila o columna) y cuantificar la fuerza global de su asociación mediante **$V$ de Cramér** (normalizada entre $0$ y $1$).
- **Cuándo usarlo**: En análisis de *churn* (cancelación o abandono de clientes) por tipo de contrato, conversión por canal de marketing, o diagnóstico de dependencia entre variables categóricas antes de entrenar un modelo.
- **Cómo leer la notación (Leyenda rápida)**:
  - $O_{ij}$ y $E_{ij}$: Frecuencia **Observada** y frecuencia **Esperada** bajo independencia en la fila $i$, columna $j$.
  - $r$ y $c$: Número total de **filas** (*rows*) y **columnas** (*columns*) de la tabla (sin contar los totales).
  - $\min(r - 1, c - 1)$: El número más pequeño entre $(r - 1)$ y $(c - 1)$. El valor máximo teórico de $\chi^2$ es $N \cdot \min(r - 1, c - 1)$; dividir entre él garantiza que $V$ quede siempre entre $0$ y $1$ sin importar el tamaño de la tabla (ej. en una tabla de $5$ países $\times$ $3$ planes, sería $\min(5-1, 3-1) = \min(4, 2) = 2$).
  - $\chi^2$: Estadístico Chi-cuadrado de independencia: $\chi^2 = \sum \frac{(O_{ij} - E_{ij})^2}{E_{ij}}$, con $E_{ij} = \frac{\text{Total Fila}_i \times \text{Total Columna}_j}{N}$.
- **Cómo interpretarlo y a qué conclusión llegar**:
  - **Frecuencias condicionales**: Nunca compares conteos crudos si los grupos tienen tamaños distintos; calcula siempre el porcentaje **por fila** (si la fila es la causa/predictor) o **por columna**.
  - **Escala práctica de $V$ de Cramér** (para tablas $2 \times 2$):
    - $V < 0.10$: Asociación despreciable / nula.
    - $0.10 \le V < 0.30$: Asociación débil a moderada.
    - $V \ge 0.30$: Asociación moderada a fuerte.
    > En tablas más grandes, los umbrales de Cohen se ajustan dividiendo por $\sqrt{\min(r-1, c-1)}$

$$V = \sqrt{\frac{\chi^2}{N \cdot \min(r - 1,\ c - 1)}}$$

![Asociación Cualitativa: Conteos vs Porcentajes por fila](assets/asociacion_cualitativa.png)

- **Ejemplo manual (Tipo de plan vs. Abandono / *Churn*)**:
  - **Cómo llegan los datos crudos:** En tu base de datos tienes $N = 200$ filas donde ambas columnas son **texto/categorías** (`plan`: Básico o Pro; `estado`: Activo o Churn):

    | `id_cliente` | `plan` (Cualitativa) | `estado` (Cualitativa) |
    | :---: | :---: | :---: |
    | 1 | Básico | Activo |
    | 2 | Básico | Churn |
    | 3 | Pro | Activo |
    | ... | ... | ... |

  - **Tabla de contingencia (conteos):** Al agrupar y contar cuántas filas caen en cada combinación, obtienes los números de la tabla (no son valores de las variables, sino **conteos de clientes**):

    | Plan \ Estado | Activo | Churn | Total Fila | % Churn (por fila) |
    | :--- | :---: | :---: | :---: | :---: |
    | **Básico** | $60$ | $40$ | **$100$** | 40.0% |
    | **Pro** | $80$ | $20$ | **$100$** | 20.0% |
    | **Total Columna** | **$140$** | **$60$** | **$200$** | **30.0%** |

  - **Paso 1 (Frecuencias esperadas $E_{ij}$ bajo independencia):** Si el plan no influyera en el *churn*, la tasa del 30% aplicaría igual a ambos grupos:
    - $E_{\text{Básico, Activo}} = \frac{100 \times 140}{200} = 70$, $\quad E_{\text{Básico, Churn}} = \frac{100 \times 60}{200} = 30$.
    - $E_{\text{Pro, Activo}} = \frac{100 \times 140}{200} = 70$, $\quad E_{\text{Pro, Churn}} = \frac{100 \times 60}{200} = 30$.
    
  - **Paso 2 (Cálculo de $\chi^2$):**

$$\chi^2 = \frac{(60 - 70)^2}{70} + \frac{(40 - 30)^2}{30} + \frac{(80 - 70)^2}{70} + \frac{(20 - 30)^2}{30} = \frac{100}{70} + \frac{100}{30} + \frac{100}{70} + \frac{100}{30} \approx 9.524$$

  - **Paso 3 (Cálculo de $V$ de Cramér):** Como es una tabla $2 \times 2$, $\min(2 - 1,\ 2 - 1) = 1$:

$$V = \sqrt{\frac{9.524}{200 \times 1}} = \sqrt{0.04762} \approx 0.218$$

- **Conclusión práctica**: Un $V \approx 0.22$ indica una asociación **débil a moderada** entre el tipo de plan y el abandono; en la tabla condicional por fila se ve con claridad que el plan Básico duplica la tasa de *churn* del plan Pro (40% frente a 20%).

```python
import numpy as np
import pandas as pd
import scipy.stats as stats

# 1. Tabla de contingencia desde datos crudos (o frecuencias)
tabla = pd.DataFrame(
    {"Activo": [60, 80], "Churn": [40, 20]},
    index=["Basico", "Pro"],
)

# 2. Porcentajes condicionales por fila (normalize="index") y por columna ("columns")
pct_fila = tabla.div(tabla.sum(axis=1), axis=0) * 100  # Básico: 40% churn, Pro: 20% churn

# 3. Estadístico Chi-cuadrado SIN corrección de Yates para coincidir con la fórmula manual
chi2, p_val, dof, esperados = stats.chi2_contingency(tabla, correction=False)
n = tabla.values.sum()
min_dim = min(tabla.shape) - 1
v_cramer = np.sqrt(chi2 / (n * min_dim))  # 0.2182...
```

---

## 2. Cuantitativa vs. Cuantitativa (Pearson, Spearman y Kendall)

- **Para qué sirve**: Medir el grado y dirección en que dos variables numéricas ($X$ e $Y$) varían conjuntamente.
* **Cuándo usarlo**: Análisis exploratorio de *features* numéricas, detección de multicolinealidad antes de ajustar una regresión lineal, o validación de relaciones entre métricas de negocio (ej. inversión publicitaria vs. ventas).

![Correlación Cuantitativa: Lineal, Monótona y No Monótona](assets/correlacion_cuantitativa.png)

- **Cómo leer la notación (Leyenda rápida)**:
  - $z_{x_i}$ y $z_{y_i}$ (*Z-score* o puntaje estándar): Mide a **cuántas desviaciones estándar** está un dato respecto a su propia media ($z_{x_i} = \frac{x_i - \bar{x}}{s_x}$). 
  **Sirve para quitar las unidades** (ej. horas vs. puntos) y comparar variables en la misma escala.
    - Si $z = 0$ es igual al promedio; 
    - Si $z > 0$ está por encima;
    - Si $z < 0$ está por debajo.   
  - $\text{Cov}(X, Y)$: Covarianza muestral $\frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{n - 1}$. Mide la dirección de la relación, pero su magnitud depende de las unidades (ej. euros vs. dólares).
  - $r$, $\rho$ (rho) y $\tau$ (tau): Coeficientes de Pearson, Spearman y Kendall, respectivamente.
  - $d_i = \text{rango}(x_i) - \text{rango}(y_i)$: Diferencia entre la posición ordenada de la observación $i$ en $X$ y en $Y$.
  - $C$ y $D$: Número de pares concordantes (ambas variables suben juntas) y pares discordantes (una sube mientras la otra baja) en Kendall.

- **Cómo interpretar $r$, $\rho$ y $\tau$ (todos viven entre $-1$ y $+1$)**:
  - **1. El signo indica la dirección:**
    - **Positivo ($> 0$):** Cuando $X$ sube, $Y$ tiende a subir (ej. horas de estudio vs. nota).
    - **Negativo ($< 0$):** Cuando $X$ sube, $Y$ tiende a bajar (ej. velocidad vs. tiempo de viaje).
    - **Cero ($\approx 0$):** Sin relación lineal (en Pearson) o sin tendencia monótona (en Spearman/Kendall).
    > Nota: puede haber una curva en "U" como $y = x^2$.

  - **2. El valor absoluto $\vert{}r\vert{}$ indica la fuerza (guía orientativa):**

    | Rango de $\vert{}r\vert{}$, $\vert{}\rho\vert{}$ o $\vert{}\tau\vert{}$ | Fuerza de la relación |
    | :---: | :--- |
    | $0.00 - 0.10$ | Nula o despreciable |
    | $0.10 - 0.30$ | Débil |
    | $0.30 - 0.50$ | Moderada |
    | $0.50 - 0.70$ | Fuerte |
    | $0.70 - 1.00$ | Muy fuerte a perfecta |

a. **Correlación de Pearson ($r$) — Relación lineal**:
Es la covarianza estandarizada; visto desde los z-scores, es literalmente el promedio del producto de los puntajes estandarizados de cada par $(x_i, y_i)$

$$r = \frac{\text{Cov}(X, Y)}{s_x \cdot s_y} = \frac{1}{n - 1} \sum_{i=1}^{n} z_{x_i} \cdot z_{y_i}$$

- Intuición de los z-scores: Si cuando $x_i$ está por encima de su media ($z_{x_i} > 0$), $y_i$ también lo está ($z_{y_i} > 0$), su producto es positivo (y si ambos están por debajo ( $- \times -$ ), menos por menos también da positivo). Si se mueven al revés ( $+ \times -$ ), el producto es negativo.
- Sensibilidad: Es muy sensible a outliers extremos; un solo punto atípico puede inflar o destruir el valor de $r$.


b. **Correlación de Spearman ($\rho$) — Relación monótona (basada en rangos)**:
Reemplaza los valores crudos de $X$ e $Y$ por sus rangos (posiciones al ordenar de menor a mayor) y calcula la correlación de Pearson sobre esos rangos. Si no hay empates, se simplifica a:

$$\rho = 1 - \frac{6 \sum_{i=1}^{n} d_i^2}{n(n^2 - 1)}$$

- Ventaja: Detecta relaciones curvas siempre que sean estrictamente crecientes o decrecientes (ej. $y = \log(x)$ o $y = e^x$), y amortigua el impacto de outliers.


c. **Correlación de Kendall ($\tau$) — Concordancia de pares**:
Compara todos los $\binom{n}{2} = \frac{n(n-1)}{2}$ pares posibles de observaciones y mide la proporción de pares que conservan el mismo orden:

$$\tau = \frac{C - D}{\binom{n}{2}} = \frac{2(C - D)}{n(n - 1)}$$

- Cuándo preferirla: Con muestras pequeñas ($n < 30$) o variables ordinales con muchos empates repetidos. Su valor absoluto suele ser ligeramente menor que Spearman para la misma relación.


### **Ejemplo manual ( Horas de estudio $X$ vs. Calificación $Y$ con $n = 4$ )**:
- **Datos crudos:** $X = [1, 2, 3, 4]$ e $Y = [2, 4, 5, 9]$.
    
  - **Paso 1 (Medias y desviaciones estándar muestrales, con $n - 1 = 3$):**
        - $\bar{x} = \frac{1 + 2 + 3 + 4}{4} = 2.5$
        - $s_x = \sqrt{\frac{(1-2.5)^2 + (2-2.5)^2 + (3-2.5)^2 + (4-2.5)^2}{3}} = \sqrt{\frac{5.0}{3}} \approx 1.291$
        - $\bar{y} = \frac{2 + 4 + 5 + 9}{4} = 5.0$
        - $s_y = \sqrt{\frac{(2-5)^2 + (4-5)^2 + (5-5)^2 + (9-5)^2}{3}} = \sqrt{\frac{26.0}{3}} \approx 2.944$

  - **Paso 2 (Cálculo de *z-scores* y su producto para cada fila):**
    - Ejemplo de cómo se llena la Fila 1 ( $x_1 = 1, \dots, y_1 = 2$ ):
      $z_{x_1} = \frac{1 - 2.5}{1.291} = -1.162$, $\quad z_{y_1} = \frac{2 - 5.0}{2.944} = -1.019$, $\quad \text{producto} = (-1.162)(-1.019) = +1.184$.

    | $i$ | $x_i$ | $y_i$ |	$z_{x_i}$ |	$z_{y_i}$ |	$z_{x_i} \cdot z_{y_i}$ |
    |:---|:---|:---|:---|:---|:---|
    |1 | 1 | 2 | $-1.162$ | $-1.019$ | $+1.184$ |
    |2 | 2 | 4 | $-0.387$ |	$-0.340$ | $+0.132$ |
    |3 | 3 | 5 | $+0.387$ | $0.000$ | $0.000$ |
    |4 | 4 | 9 | $+1.162$ | $+1.359$ | $+1.579$ |

  - **Paso 3 (Pearson $r$):** Sumamos la última columna y dividimos entre $n - 1 = 3$:

    $$r = \frac{1.184 + 0.132 + 0.000 + 1.579}{4 - 1} = \frac{2.895}{3} \approx 0.965$$

  - **Paso 4 (Spearman $\rho$ y Kendall $\tau$):** Al ordenar $X$ de menor a mayor, $Y$ ya queda perfectamente ordenado de menor a mayor (`[2, 4, 5, 9]`). Por tanto, todas las diferencias de rangos son $d_i = 0$ y los $\binom{4}{2} = 6$ pares son concordantes ($C = 6, D = 0$):
    - $\rho = 1 - \frac{0}{4(16 - 1)} = 1.000$
    - $\tau = \frac{6 - 0}{6} = 1.000$

- **Conclusión práctica**: La relación no es una recta perfecta ($r = 0.965$, porque el salto final de $5$ a $9$ rompe la linealidad), pero sigue siendo **positiva y muy fuerte**; además, es **perfectamente monótona** ($\rho = 1.0$ y $\tau = 1.0$).


```python
import numpy as np
import pandas as pd
import scipy.stats as stats

df = pd.DataFrame({
    "horas_estudio": [1, 2, 3, 4],
    "calificacion": [2, 4, 5, 9],
})

# 1. Pearson manual usando z-scores (ddof=1 para desviación muestral)
zx = (df["horas_estudio"] - df["horas_estudio"].mean()) / df["horas_estudio"].std(ddof=1)
zy = (df["calificacion"] - df["calificacion"].mean()) / df["calificacion"].std(ddof=1)
r_manual = (zx * zy).sum() / (len(df) - 1)  # 0.9648...

# 2. Comparación directa con scipy.stats
r, p_r = stats.pearsonr(df["horas_estudio"], df["calificacion"])     # r = 0.9648
rho, p_rho = stats.spearmanr(df["horas_estudio"], df["calificacion"]) # rho = 1.0000
tau, p_tau = stats.kendalltau(df["horas_estudio"], df["calificacion"]) # tau = 1.0000

# 3. En EDA sobre muchas columnas numéricas con Pandas:
matriz_spearman = df.corr(method="spearman")  # También admite "pearson" o "kendall"
```

---

## 3. Cualitativa vs. Cuantitativa (Coeficiente Eta $\eta$, $\eta^2$ y Visualización)

- **Para qué sirve**: Cuantificar qué tan bien una variable categórica (ej. plan, departamento, país) separa o explica los valores de una variable numérica continua (ej. salario, gasto_mensual).
- **Cuándo usarlo**: En EDA para evaluar qué features categóricas aportan señal predictiva real hacia un target numérico continuo, acompañado siempre de boxplots agrupados y curvas de densidad (KDE) superpuestas.

![Asociación Mixta: Boxplots agrupados y densidades superpuestas](assets/asociacion_mixta_eta.png)

- **Cómo leer la notación (Leyenda rápida)**:
    - $k$: Número de categorías (grupos) distintas en la variable cualitativa.
    - $n_j$ y $\bar{y}_j$: Tamaño muestral y media de la variable numérica dentro del grupo $j$.
    - $\bar{y}$: Media global de toda la variable numérica (juntando todos los grupos).
    - $\text{SSB}$ (Sum of Squares Between): Variabilidad entre grupos (distancia de cada media grupal $\bar{y}_j$ respecto a la media global $\bar{y}$).
    - $\text{SST}$ (Sum of Squares Total): Variabilidad total de todos los datos respecto a $\bar{y}$.
- **Cómo interpretarlo y a qué conclusión llegar:**
    - Eta-cuadrado ($\eta^2$): Se interpreta exactamente igual que el $R^2$ de una regresión lineal: es la proporción de varianza total explicada por la pertenencia al grupo.
    - Eta ($\eta = \sqrt{\eta^2}$): Es la raíz cuadrada (análogo al coeficiente de correlación, siempre $\ge 0$ porque las categorías no tienen signo/dirección).
    - Escala práctica de $\eta^2$ (Cohen):
        - $\eta^2 \approx 0.01$: Efecto pequeño (las distribuciones se solapan casi por completo).
        - $\eta^2 \approx 0.06$: Efecto mediano.
        - $\eta^2 \ge 0.14$: Efecto grande (las categorías separan claramente a la variable numérica).

$$\eta^2 = \frac{\text{SSB}}{\text{SST}} = \frac{\sum_{j=1}^{k} n_j (\bar{y}_j - \bar{y})^2}{\sum_{i=1}^{N} (y_i - \bar{y})^2} \qquad \vert{} \qquad \eta = \sqrt{\eta^2}$$


- **Ejemplo manual (Salario mensual según categoría de puesto con $N = 6$)**:

  - **Cómo llegan los datos crudos:** En tu base de datos de RR. HH. tienes $N = 6$ empleados con una columna categórica (`categoria`) y una numérica continua (`salario`):

    | `id_empleado` | `categoria` (Cualitativa) | `salario` (Cuantitativa) |
    | :---: | :---: | :---: |
    | 1 | Junior | 1800 |
    | 2 | Junior | 2000 |
    | 3 | Junior | 2200 |
    | 4 | Senior | 3800 |
    | 5 | Senior | 4000 |
    | 6 | Senior | 4200 |

      Al agrupar por categoría obtenemos:
      - **Junior ($n_1 = 3$):** `[1800, 2000, 2200]` $\implies \bar{y}_1 = 2000$.
      - **Senior ($n_2 = 3$):** `[3800, 4000, 4200]` $\implies \bar{y}_2 = 4000$.

      - **Media global**: $\bar{y} = \frac{2000 \times 3 + 4000 \times 3}{6} = 3000$.

  - **Paso 1 (Variabilidad entre grupos — SSB):**
    $$\text{SSB} = 3(2000 - 3000)^2 + 3(4000 - 3000)^2 = 3(1{,}000{,}000) + 3(1{,}000{,}000) = 6{,}000{,}000$$
  - **Paso 2 (Variabilidad total — SST):**
    $$\text{SST} = (1800 - 3000)^2 + (2000 - 3000)^2 + (2200 - 3000)^2 + (3800 - 3000)^2 + (4000 - 3000)^2 + (4200 - 3000)^2$$

    $$\text{SST} = 1{,}440{,}000 + 1{,}000{,}000 + 640{,}000 + 640{,}000 + 1{,}000{,}000 + 1{,}440{,}000 = 6{,}160{,}000$$

  - **Paso 3 (Cálculo de $\eta^2$ y $\eta$):**
    $$\eta^2 = \frac{\text{Variabilidad explicada por el grupo (SSB)}}{\text{Variabilidad total (SST)}} =  \frac{6{,}000{,}000}{6{,}160{,}000} \approx 0.974 \qquad \implies \qquad \eta = \sqrt{0.974} \approx 0.987$$


- **Conclusión práctica**: La categoría (`Junior` vs. `Senior`) explica el **97.4%** de la variabilidad total de los salarios ($\eta^2 = 0.974$). Visualmente, sus *boxplots* y curvas de densidad aparecen completamente separados sin solapamiento.
  - **Cómo leer ambos valores (ambos son adimensionales, sin unidades):**
    - **$\eta^2 = 0.974$ (sin raíz) → Varianza explicada (escala cuadrática, análoga a $R^2$):** Es el dato principal para la conclusión. Se lee como **porcentaje**: del 100% de la variación en los salarios, el 97.4% se debe al salto entre `Junior` y `Senior`, y solo el 2.6% restante a diferencias internas dentro de cada grupo.
    - **$\eta = 0.987$ (con raíz) → Fuerza de asociación (escala lineal, análoga a $|r|$ de Pearson; cuando solo hay 2 grupos, $\eta = |r|$):** **No** es un porcentaje ni se usa para redactar el "cuánto explica". Sirve únicamente para **comparar** la fuerza de esta variable categórica en la misma escala $[0, 1]$ que las correlaciones lineales de Pearson ($r$) o Spearman ($\rho$) de otras variables numéricas (por ejemplo, comparar `categoria` con $\eta = 0.987$ frente a `edad` con $r = 0.60$).


```python
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "categoria": ["Junior", "Junior", "Junior", "Senior", "Senior", "Senior"],
    "salario": [1800, 2000, 2200, 3800, 4000, 4200],
})

def calcular_eta(df: pd.DataFrame, col_cat: str, col_num: str) -> tuple[float, float]:
    media_global = df[col_num].mean()
    # Variabilidad total (SST)
    sst = ((df[col_num] - media_global) ** 2).sum()
    # Variabilidad entre grupos (SSB)
    grupos = df.groupby(col_cat)[col_num].agg(["count", "mean"])
    ssb = (grupos["count"] * (grupos["mean"] - media_global) ** 2).sum()

    eta_cuadrado = ssb / sst
    eta = np.sqrt(eta_cuadrado)
    return eta, eta_cuadrado

eta, eta2 = calcular_eta(df, "categoria", "salario")  # eta = 0.9869, eta2 = 0.9740 (97.4%)
```

---

## 🎨 Regenerar Visualizaciones

Para generar o actualizar las imágenes de la carpeta `assets/`, ejecuta desde la raíz del repositorio:

```bash
python 05_cheatsheets/03_correlacion_y_asociacion/plots.py
```