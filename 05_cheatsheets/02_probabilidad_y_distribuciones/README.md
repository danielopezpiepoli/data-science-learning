# 02. Probabilidad y Distribuciones

Guía de referencia rápida para cuantificar la incertidumbre, diseñar estrategias de muestreo, modelar fenómenos aleatorios discretos y continuos, y comprender las distribuciones muestrales que sostienen la inferencia estadística (conteos de éxitos en $n$ intentos, eventos raros por unidad de tiempo, tiempos de espera, mediciones continuas simétricas o muestras pequeñas).

---

## Script de visualizaciones: `cheatsheets/02_probabilidad_y_distribuciones/plots.py`
Este script crea automáticamente la subcarpeta `assets/` y genera 4 figuras de alta resolución que ilustran cada sección del documento:
1. `distribuciones_discretas.png`: Funciones de masa de probabilidad (PMF) para Binomial (variando $p$) y Poisson (variando $\lambda$).
2. `distribuciones_continuas.png`: Funciones de densidad (PDF) para Normal (efecto de $\mu$ y $\sigma$) y Exponencial (tiempos de espera según $\lambda$).
3. `distribuciones_muestrales.png`: Convergencia de $t$-Student hacia $\mathcal{N}(0,1)$ al aumentar los grados de libertad ($\nu$), junto a $\chi^2$ y $F$ de Snedecor.
4. `teorema_central_limite.png`: Simulación empírica demostrando cómo las medias muestrales de una variable fuertemente asimétrica (Exponencial) convergen a una Normal conforme crece $n$. 

---

## 🧭 Tabla de Decisión Rápida

| Escenario / Fenómeno en tus datos | Modelo / Herramienta | Parámetros clave | Por qué |
| :--- | :--- | :--- | :--- |
| **Actualizar creencias con nueva evidencia** | Teorema de Bayes | $P(A), P(B \mid A), P(B)$ | Corrige el sesgo de tasa base (*base-rate fallacy*) en eventos raros (fraude, diagnósticos). |
| **Un solo ensayo binario (Éxito / Fracaso)** | Bernoulli | $p$ | Modela un evento atómico (clic / no clic, conversión / abandono). |
| **Conteo de éxitos en $n$ intentos fijos** | Binomial | $n, p$ | Ensayos independientes con probabilidad constante $p$ (ej. conversiones en $n$ visitas). |
| **Conteo de eventos raros en tiempo/espacio fijo** | Poisson | $\lambda$ | Sin límite superior fijo; eventos independientes a tasa constante $\lambda$ (ej. tickets/hora). |
| **Tiempo de espera entre eventos de Poisson** | Exponencial | $\lambda$ (o $\beta = 1/\lambda$) | Variable continua positiva con propiedad de falta de memoria (ej. tiempo entre fallos). |
| **Medición continua simétrica alrededor de un centro** | Normal (Gaussiana) | $\mu, \sigma$ | Suma de múltiples factores independientes; base de estandarización $Z$. |
| **Inferencia con muestras pequeñas ($\sigma$ desconocida)** | $t$ de Student | $\nu = n - 1$ | Colas más pesadas que la Normal para compensar la incertidumbre al estimar $\sigma$ con $s$. |

---

## 1. Población, Muestra y Tipos de Muestreo

- **Para qué sirve**: Definir cómo extraer un subconjunto representativo ($n$) de una población ($N$) para estimar parámetros desconocidos ($\mu, \sigma, p$) mediante estadísticos muestrales ($\bar{x}, s, \hat{p}$), de manera que  las conclusiones estadísticamente válidas se puedan generalizar sin sesgos.
- **Cuándo usarlo**: En encuestas, diseño de experimentos (A/B testing), validación cruzada en Machine Learning y auditorías de calidad de datos.
- **Cómo interpretarlo y a qué conclusión llegar**:
  - **Muestreo Probabilístico:** Todos los individuos tienen una probabilidad conocida ($> 0$) de ser elegidos. Es el **único** que permite calcular errores estándar e intervalos de confianza válidos.
  - **Muestreo No Probabilístico:** Selección por criterio o facilidad. Útil en fases exploratorias rápidas, pero introduce **sesgo de selección** y prohíbe generalizar resultados a toda la población.

| Tipo | Técnica | Cómo funciona | Cuándo usarla |
| :--- | :--- | :--- | :--- |
| **Probabilístico** | **Aleatorio Simple (MAS)** | Cada elemento tiene exactamente la misma probabilidad de ser elegido (sorteo puro). | Poblaciones homogéneas con marco muestral completo y accesible. |
| **Probabilístico** | **Sistemático** | Se elige un punto de partida aleatorio y luego cada $k$-ésimo elemento ($k = N/n$). | Flujos continuos o líneas de producción (cuidado si hay periodicidad oculta). |
| **Probabilístico** | **Estratificado** | Se divide la población en subgrupos homogéneos (*estratos*, ej. país, plan) y se muestrea dentro de cada uno. | Cuando hay subgrupos minoritarios importantes o clases desbalanceadas (`stratify=y` en ML). |
| **Probabilístico** | **Por Conglomerados (Clústeres)** | Se seleccionan aleatoriamente grupos naturales completos (ej. ciudades, sucursales) y se mide a todos dentro. | Poblaciones muy dispersas geográficamente donde muestrear individuos sueltos es muy caro. |
| **No Probabilístico** | **Conveniencia / Bola de Nieve** | Se captan sujetos accesibles o referidos por otros participantes. | Poblaciones ocultas o difíciles de contactar; alto riesgo de sesgo. |
| **No Probabilístico** | **Por Cuotas** | Se fijan cuotas por subgrupo (ej. 50% hombres, 50% mujeres), pero la selección dentro de cada cuota no es aleatoria. | Estudios de mercado rápidos cuando no existe un marco muestral completo. |

- **Sesgos críticos en Data Science**:
  - **Sesgo de selección:** La muestra no refleja a la población real (ej. entrenar un modelo de crédito solo con clientes aprobados).
  - **Sesgo de supervivencia (*Survivorship Bias*):** Analizar únicamente los casos que "sobrevivieron" a un filtro e ignorar los que fallaron (ej. estudiar empresas exitosas sin incluir las que quebraron, o analizar usuarios activos ignorando los que hicieron *churn*).
  - **Fuga de datos (*Data Leakage*):** Ajustar imputaciones o escaladores (`StandardScaler`) antes de dividir en `train` y `test`, filtrando información del futuro hacia el entrenamiento.

- **Ejemplos manuales (sobre una base de $N = 10,000$ clientes para extraer $n = 200$)**:
  - **Aleatorio Simple (MAS):** Se asigna un número del $1$ al $10,000$ a cada cliente y se sortean $200$ números sin reemplazo (cada cliente tiene probabilidad $\frac{200}{10,000} = 0.02$).
  - **Sistemático:** Se calcula el salto $k = \frac{N}{n} = \frac{10,000}{200} = 50$. Se sortea un inicio aleatorio entre $1$ y $50$ (ej. $r = 17$) y se seleccionan los registros $17, 67, 117, 167, \dots$ hasta completar $200$.
  - **Estratificado Proporcional:** La base se divide en **Básico** ($7,000$), **Pro** ($2,500$) y **Enterprise** ($500$). Aplicando la fracción $f = \frac{200}{10,000} = 0.02$ a cada estrato:
    - $\text{Básico} = 7,000 \times 0.02 = 140$, $\text{Pro} = 2,500 \times 0.02 = 50$, $\text{Enterprise} = 500 \times 0.02 = 10$.
  - **Por Conglomerados (Clústeres):** Si los $10,000$ clientes están repartidos en $100$ sucursales de $100$ clientes cada una, se sortean $2$ sucursales al azar y se encuesta a **todos** los clientes dentro de esas $2$ sucursales ($2 \times 100 = 200$).
  - **Conclusión práctica:** Un sorteo simple puede dejar fuera por azar al segmento Enterprise (5% del total). Al estratificar, aseguras representación exacta ($140 + 50 + 10 = 200$) y reduces la varianza del estimador.

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(42) # generador aleatorio con semilla 42

# Base simulada de N = 10,000 clientes con estrato (plan) y conglomerado (sucursal)
df = pd.DataFrame({
    "id_cliente": np.arange(1, 10_001), # tendrá un len de 10.000
    "plan": ["Basico"] * 7_000 + ["Pro"] * 2_500 + ["Enterprise"] * 500, # para llenar los conglomerados
    "sucursal": rng.integers(1, 101, size=10_000),  # 100 sucursales con 10.000 enteros aleatorios entre 1 y 100
})
n = 200

# 1. Muestreo Aleatorio Simple (MAS)
muestra_mas = df.sample(
    n=n,                # .sample(n=200): extrae 200 filas al azar
    replace=False,      # un mismo cliente no sale dos veces
    random_state=42)    
                                                                #  

# 2. Muestreo Sistemático (salto k = N / n)
k = len(df) // n  # 10000 // 200 = 50 (división entera)
inicio = rng.integers(0, k) # establece un número aleatorio entre 0 y 49
muestra_sistematica = df.iloc[inicio::k].head(n)  # slicing de Python ([start : stop : step]) 
                                                  # -> ej: [inicio=17 (ej de numero aleatorio inicial) : head(n)=200 (no pasar de n=200 registros del total de 10.000) : k=50 (resultado de k)]

# 3. Muestreo Estratificado Proporcional (exactamente 140 Basico, 50 Pro, 10 Enterprise)
fraccion = n / len(df)  # 200 / 10000 = 0.02 (2%)
muestra_estratificada = df.groupby(
    "plan",     # divide la tabla en 3 subtablas (Basico, Pro, Enterprise)
    group_keys=False).sample(   # evita que Pandas añada el nombre del plan como índice extra
        frac=fraccion,      # toma fraccion=0.02 de filas dentro de cada grupo por separado 
        random_state=42)

# 4. Muestreo por Conglomerados (seleccionar 2 sucursales completas al azar)
sucursales_elegidas = rng.choice(
    df["sucursal"].unique(),    # saca la lisa de 100 sucursales sin duplicados 
    size=2,     # sortea 2 sucursales de entre las 100
    replace=False)
muestra_conglomerados = df[df["sucursal"].isin(sucursales_elegidas)]    # devuelve todos los clientes que pertenezcan a cualquiera de esas size=2 sucursales

# 5. Aplicación en Machine Learning: partición train/test estratificada
X = df[["id_cliente", "sucursal"]]
y = df["plan"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.02, stratify=y, random_state=42
)
# y_test mantiene la proporción exacta: 140 Basico (70%), 50 Pro (25%) y 10 Enterprise (5%)
```

---

## 2. Probabilidad Condicional y Teorema de Bayes

- **Para qué sirve**: Calcula la probabilidad de que ocurra una hipótesis $A$ dado que ya observamos una evidencia $B$ (actualizando nuestra creencia previa a medida que llega nueva información).
* **Cuándo usarlo**: En sistemas de detección de fraude, filtros de spam, diagnóstico médico, clasificación probabilística (Naive Bayes) y evaluación de métricas de modelos desbalanceados.

- **Axiomas y reglas básicas**:
  - **Cómo se calcula $P(A)$ según el contexto:**
    - *Enfoque clásico (equiprobabilidad — Regla de Laplace):* $P(A) = \frac{\text{Casos favorables}}{\text{Casos totales}}$ (solo válido si todos los resultados tienen la misma probabilidad, como un dado justo).
    - *Enfoque frecuentista (datos empíricos):* $P(A) \approx \frac{n_A}{N}$ (frecuencia relativa observada en un dataset histórico).
    - *Enfoque bayesiano:* Grado de creencia previa (*prior*) que se actualiza con nueva evidencia.
        - **Rango y certeza:** $0 \le P(A) \le 1$, donde $P(\Omega) = 1$ (evento seguro) y $P(\emptyset) = 0$ (evento imposible).
        - **Complemento:** $P(A^c) = 1 - P(A)$.
        - **Regla de la suma (Unión):** $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
        - **Regla del producto (Intersección):** $P(A \cap B) = P(A \mid B) \cdot P(B)$ (si $A$ y $B$ son independientes, se simplifica a $P(A) \cdot P(B)$ ).
        - **Probabilidad condicional:** $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ con $P(B) > 0$.

- **Cómo leer la notación (Leyenda rápida con un dado de 6 caras, $\Omega = \lbrace 1, 2, 3, 4, 5, 6 \rbrace$)**:
  - $\Omega$ y $\emptyset$: **Espacio muestral** (todos los resultados posibles: $\lbrace 1, 2, 3, 4, 5, 6 \rbrace$) y **conjunto vacío** (ningún resultado posible, ej. sacar un $7$).
  - $P(A)$: Probabilidad de que ocurra el evento $A$.
    - *Ejemplo*: Sea $A$ sacar número par $\lbrace 2, 4, 6 \rbrace \implies P(A) = \frac{3}{6} = 0.50$.
  - $P(A^c)$ (o $P(\bar{A})$ ): Probabilidad del **complemento** de $A$ (que **no** ocurra $A$).
    - *Ejemplo*: Que no salga par (es decir, sacar impar $\lbrace 1, 3, 5 \rbrace$) $\implies P(A^c) = 1 - 0.50 = 0.50$.
  - $P(A \cap B)$: Probabilidad de la **intersección** (un solo escenario: que ocurran $A$ **y** $B$ simultáneamente).
    - *Ejemplo*: Con $A = \lbrace 2, 4, 6 \rbrace$ (par) y $B = \lbrace 4, 5, 6 \rbrace$ (mayor que 3), solo sirven los números que cumplen **ambas** condiciones a la vez: $A \cap B = \lbrace 4, 6 \rbrace \implies P(A \cap B) = \frac{2}{6} \approx 0.333$.
  - $P(A \cup B)$: Probabilidad de la **unión** (tres escenarios posibles: que ocurra solo $A$, **o** solo $B$, **o** ambos a la vez).
    - *Ejemplo*: Sirven los solo pares $\lbrace 2 \rbrace$, los solo mayores que 3 $\lbrace 5 \rbrace$, y los que cumplen ambas $\lbrace 4, 6 \rbrace$: $A \cup B = \lbrace 2, 4, 5, 6 \rbrace \implies P(A \cup B) = \frac{4}{6} \approx 0.667$.
    > Observa cómo verifica la regla de la suma: $P(A) + P(B) - P(A \cap B) = \frac{3}{6} + \frac{3}{6} - \frac{2}{6} = \frac{4}{6}$
  - $P(A \mid B)$: Probabilidad **condicional** de que ocurra $A$ **dado que** (sabiendo que) ya ocurrió $B$.
    - *Ejemplo*: Sabiendo que salió mayor que 3 (nuestro universo se reduce a $B = \lbrace 4, 5, 6 \rbrace$, solo 3 casos posibles), ¿cuál es la probabilidad de que además sea par ($\lbrace 4, 6 \rbrace$)? $\implies P(A \mid B) = \frac{2}{3} \approx 0.667$.

* **Cómo interpretarlo y a qué conclusión llegar**:
    * Independencia: Dos eventos son independientes si $P(A \cap B) = P(A) \cdot P(B)$ (saber que ocurrió $B$ no cambia la probabilidad de $A$).
    * La trampa de la Tasa Base (Base-Rate Fallacy): Cuando un evento es muy raro (prevalencia $P(A)$ baja), incluso una prueba con 99% de sensibilidad generará una gran cantidad de falsos positivos, haciendo que $P(A \mid B)$ sea mucho menor de lo que dicta la intuición.

$$P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B)}$$

$$\text{Ley de Probabilidad Total:} \qquad P(B) = P(B \mid A)P(A) + P(B \mid A^c)P(A^c)$$

- **Ejemplo manual (Detección de fraude a partir de conteos reales)**:
  Supón que analizas un registro histórico de **$N = 10,000$ transacciones** evaluadas por el sistema de alertas, donde los datos llegan organizados en esta matriz de frecuencias:

  | Estado Real \ Predicción | Alerta Activada ($\text{Alerta}$) | Sin Alerta ($\text{No Alerta}$) | Total Real |
  | :--- | :---: | :---: | :---: |
  | **Fraude ($F$)** | $95$ *(Verdaderos Positivos)* | $5$ *(Falsos Negativos)* | **$100$** |
  | **Legítima ($F^c$)** | $495$ *(Falsos Positivos)* | $9,405$ *(Verdaderos Negativos)* | **$9,900$** |
  | **Total Alertas** | **$590$** | **$9,410$** | **$10,000$** |

  1. **Extracción de probabilidades desde los datos:**
        - **Tasa base (prevalencia):** $P(F) = \frac{100}{10,000} = 0.01 \implies P(F^c) = \frac{9,900}{10,000} = 0.99$ ($\rightarrow$ Solo el 1% de las transacciones son fraudulentas).
        - **Sensibilidad (Recall):** $P(\text{Alerta} \mid F) = \frac{95}{100} = 0.95$ ($\rightarrow$ Si hay fraude, la alerta salta el 95% de las veces).
        - **Especificidad y Falsos Positivos:** La especificidad es $P(\text{No Alerta} \mid F^c) = \frac{9,405}{9,900} = 0.95$, por lo que la tasa de falsos positivos es $P(\text{Alerta} \mid F^c) = \frac{495}{9,900} = 0.05$ ($\rightarrow$ Si es legítima, la alerta salta por error el 5% de las veces).

    2. **Aplicación del Teorema de Bayes** (¿si salta una alerta, cuál es la probabilidad real de fraude, $P(F \mid \text{Alerta})$?):

$$
P(\text{Alerta}) = (0.95 \times 0.01) + (0.05 \times 0.99) = 0.0095 + 0.0495 = 0.0590
$$

$$P(F \mid \text{Alerta}) = \frac{0.0095}{0.0590} \approx 0.1610 \quad (\text{es decir, } 16.1\%)$$

> **Nota:** En la tabla se ve al instante sin fórmulas: de las 590 alertas que saltaron en total, solo 95 eran fraude real ($\frac{95}{590} = 0.161$, es decir, 16.1%).

- **Conclusión práctica**: Aunque el detector tiene un 95% de sensibilidad y un 95% de especificidad, el 83.9% (porque $100 - 16.1 = 83.9$%) de las alertas (495 de 590) serán falsas alarmas debido a que el fraude real es muy poco frecuente (1%). Nunca evalúes un clasificador desbalanceado usando solo *accuracy*; revisa siempre la precisión (*precision*) y el *PR-AUC*.



```python
import pandas as pd
from sklearn.naive_bayes import BernoulliNB

# 1. Datos crudos tal como llegan de una matriz de confusión / histórico
datos = pd.DataFrame(
    {"Alerta": [95, 495], "Sin_Alerta": [5, 9405]},
    index=["Fraude", "Legitima"],
)
total = datos.values.sum()

# 2. Probabilidades empíricas
p_f = datos.loc["Fraude"].sum() / total                                           # 0.01 (Prior)
p_alerta_dado_f = datos.loc["Fraude", "Alerta"] / datos.loc["Fraude"].sum()       # 0.95 (Sensibilidad)
p_alerta_dado_no_f = datos.loc["Legitima", "Alerta"] / datos.loc["Legitima"].sum() # 0.05 (Tasa Falsos Positivos)

# 3. Teorema de Bayes (Precision del detector tras 1ª evidencia)
p_alerta = p_alerta_dado_f * p_f + p_alerta_dado_no_f * (1 - p_f)
p_f_dado_alerta = (p_alerta_dado_f * p_f) / p_alerta  # 0.1610 (16.1%)

# 4. Actualización secuencial: llega una 2ª evidencia independiente (ej. IP extranjera)
# El posterior anterior (0.1610) pasa a ser nuestro nuevo prior
p_ip_dado_f = 0.80      # 80% de los fraudes vienen de IP extranjera
p_ip_dado_no_f = 0.10   # 10% de las legítimas vienen de IP extranjera

p_ip = p_ip_dado_f * p_f_dado_alerta + p_ip_dado_no_f * (1 - p_f_dado_alerta)
p_f_final = (p_ip_dado_f * p_f_dado_alerta) / p_ip    # 0.6056 (60.6% -> ahora sí es muy probable)

# 5. Aplicación en Machine Learning: Clasificador Naive Bayes con múltiples features binarias
# X: [alerta_activada, ip_extranjera], y: [0 = Legítima, 1 = Fraude]
X_train = [[1, 1], [1, 0], [0, 1], [0, 0], [1, 1], [0, 0]]
y_train = [1, 0, 0, 0, 1, 0]

modelo_nb = BernoulliNB().fit(X_train, y_train)
prob_clases = modelo_nb.predict_proba([[1, 1]])  # Devuelve [P(Legítima | X), P(Fraude | X)]
```

---

## 3. Distribuciones Discretas (PMF)

Modelan variables aleatorias que toman valores enteros contables ($k \in \lbrace 0, 1, 2, \dots \rbrace$). La **Función de Masa de Probabilidad (PMF)** entrega directamente la probabilidad exacta de observar $k$: $P(X = k)$, mientras que la **Función de Distribución Acumulada (CDF)** suma probabilidades hasta $k$: $F(k) = P(X \le k)$.

![Distribuciones Discretas: Binomial y Poisson](assets/distribuciones_discretas.png)

- **Cómo leer la notación (Leyenda rápida)**:
    - $X$ y $k$: $X$ es la **variable aleatoria** (ej. "número de clics"); $k$ es un **valor numérico concreto** que puede tomar (ej. $k = 3$ clics).
    - $p$ y $q$: $p$ es la **probabilidad de éxito** en un intento ($0 \le p \le 1$); $q = 1 - p$ es la **probabilidad de fracaso**.
    - $n$ y $\binom{n}{k}$: $n$ es el **total de intentos fijos**; $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ es el **coeficiente combinatorio** (" $n$ sobre $k$ "), que cuenta de cuántas formas distintas pueden ordenarse $k$ éxitos dentro de $n$ intentos.
    - $\lambda$ (lambda): **Tasa media** de ocurrencia de un evento por unidad de tiempo, área o volumen (ej. $\lambda = 4$ tickets/minuto).
    - $e$ y $k!$: $e \approx 2.71828$ es la constante de Euler; $k!$ es el **factorial** ($k! = k \times (k-1) \times \dots \times 1$, con $0! = 1$).
    - $E\left[X\right]$ y $\text{Var}(X)$: **Esperanza matemática** (promedio teórico a largo plazo) y **Varianza** (dispersión alrededor de $E\left[X\right]$ ; su raíz cuadrada $\sqrt{\text{Var}(X)}$ es la desviación estándar).


### Distribución de Bernoulli ($\text{Bernoulli}(p)$ )

- **Para qué sirve**: Modela un **único** experimento binario con dos resultados posibles: éxito ($1$) con probabilidad $p$, o fracaso ($0$) con probabilidad $q = 1 - p$.
- **Cuándo usarla**: Para representar una fila individual en un problema de clasificación binaria o el resultado aislado de un usuario en un A/B test.
- **Cómo interpretarla**: Su esperanza es directamente $p$, y su varianza alcanza el máximo en $p = 0.50$ ($\text{Var}(X) = 0.25$, máxima incertidumbre). Cuando $p$ se acerca a $0$ o $1$, la varianza tiende a $0$.

$$P(X = k) = p^k (1 - p)^{1 - k}, \quad k \in \lbrace 0, 1 \rbrace$$

$$E[X] = p \qquad \vert{} \qquad \text{Var}(X) = p(1 - p)$$

- **Ejemplo manual (Conversión individual en una landing page)**:
  - **Cómo llegan los datos:** Tienes el registro histórico de las últimas $N = 1,000$ visitas individuales a una página (`[0, 0, 1, 0, 0, 0, 1, ...]`), donde $180$ usuarios hicieron clic en "Comprar" ($1$) y $820$ abandonaron ($0$).
  - **Estimación del parámetro:** $p = \frac{180}{1,000} = 0.18 \implies q = 1 - 0.18 = 0.82$.
  - **Cálculo para el próximo usuario aislado ($n = 1$):**
    - Probabilidad de que compre ($k = 1$): $P(X = 1) = (0.18)^1 (0.82)^0 = 0.18$ (18%).
    - Probabilidad de que no compre ($k = 0$): $P(X = 0) = (0.18)^0 (0.82)^1 = 0.82$ (82%).
    - Varianza del ensayo: $\text{Var}(X) = 0.18 \times 0.82 = 0.1476$.
- **Conclusión práctica**: Bernoulli es el bloque atómico de toda la estadística discreta: sumar $n$ variables $\text{Bernoulli}(p)$ independientes genera una distribución **Binomial**.

```python
import numpy as np
import scipy.stats as stats

# 1. Datos crudos: vector binario de 1,000 visitas (180 compras, 820 abandonos)
visitas = np.array([1] * 180 + [0] * 820)
p_emp = visitas.mean()  # Estimación de p = 0.18

# 2. Modelo teórico Bernoulli(p=0.18)
prob_exito = stats.bernoulli.pmf(1, p=p_emp)     # P(X = 1) = 0.18
prob_fracaso = stats.bernoulli.pmf(0, p=p_emp)   # P(X = 0) = 0.82
media, varianza = stats.bernoulli.stats(p=p_emp) # (0.18, 0.1476)

# 3. Simulación de 10 nuevos visitantes individuales
nuevos_usuarios = stats.bernoulli.rvs(p=p_emp, size=10, random_state=42) # array([0, 1, 0, 0, 0, 0, 0, 1, 0, 0]) -> siempre en [1] y [7] (2do y 8vo) dada la semilla=42
```


### Distribución Binomial ($\text{Binomial}(n, p)$ )

* **Para qué sirve**: Calcula la probabilidad de obtener exactamente $k$ éxitos en $n$ ensayos de Bernoulli independientes con probabilidad constante $p$.
* **Cuándo usarla**: Número de clics en $n$ impresiones, piezas defectuosas en un lote de tamaño $n$, o usuarios que convierten en una muestra fija.
* **Cómo interpretarla**: Si $n \cdot p \ge 10$ y $n(1 - p) \ge 10$, la Binomial se aproxima muy bien mediante una distribución Normal $\mathcal{N}(np, np(1-p))$.

$$P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}, \quad k \in \{0, 1, \dots, n\}$$

$$E[X] = np \qquad \vert{} \qquad \text{Var}(X) = np(1 - p) \qquad \vert{} \qquad \sigma = \sqrt{\text{Var}(X)} = \sqrt{np(1 - p)}$$


* **Ejemplo manual** (Apertura de campaña de email marketing):
    - Cómo llegan los datos: En campañas anteriores enviadas a $5,000$ suscriptores, $1,000$ abrieron el correo, lo que fija una tasa histórica de apertura $p = \frac{1,000}{5,000} = 0.20$. Hoy envías un lote de prueba a $n = 10$ clientes independientes.
    - Pregunta: ¿Cuál es la probabilidad de que lo abran exactamente $k = 3$ clientes?
        - Paso 1 (Combinaciones posibles): $\binom{10}{3} = \frac{10!}{3! \cdot 7!} = \frac{10 \times 9 \times 8}{3 \times 2 \times 1} = 120$ formas distintas de elegir qué $3$ clientes abren el correo.
        - Paso 2 (Probabilidad):

            $$P(X = 3) = \binom{10}{3} (0.20)^3 (0.80)^7 = 120 \times 0.008 \times 0.2097 \approx 0.2013 \quad \text{(es decir, } 20.1\text{\%)}$$

* **Conclusión práctica**: El valor esperado es $E(X) = 10 \times 0.20 = 2$ aperturas (con desviación $\sigma = \sqrt{10 \times 0.20 \times 0.80} \approx 1.26$). Observar $3$ aperturas tiene una probabilidad del 20.1%, completamente dentro de la variación aleatoria normal.


```python
import scipy.stats as stats

n, p = 10, 0.20

prob_exacta_3 = stats.binom.pmf(3, n, p)       # P(X = 3)  = 0.2013... (20.1%)
prob_hasta_3 = stats.binom.cdf(3, n, p)        # P(X <= 3) = 0.8791... (87.9%)
prob_mas_de_3 = stats.binom.sf(3, n, p)        # P(X > 3)  = 1 - CDF(3) = 0.1208... (12.1%)

# Simulación de 1,000 lotes de 10 correos cada uno
simulacion_lotes = stats.binom.rvs(n, p, size=1_000, random_state=42)
```

### Distribución de Poisson ( $\text{Poisson}(\lambda)$ )

* **Para qué sirve**: Modela el número de veces que ocurre un evento raro en un intervalo fijo de tiempo, área o volumen, dada una tasa media constante $\lambda$ (sin un techo fijo $n$ de intentos).
* **Cuándo usarla**: Tickets de soporte recibidos por hora, caídas de un servidor al mes, llamadas en un call center o llegadas de clientes.
* **Cómo interpretarla**: Su propiedad distintiva es la equidispersión: la media y la varianza son idénticas ( $E\left[X\right] = \text{Var}(X) = \lambda$ ). Si en tus datos reales la varianza es mucho mayor que la media ( $\text{Var}(X) \gg E\left[X\right]$ ), existe sobredispersión y conviene usar una Binomial Negativa.

$$P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \quad k \in \lbrace 0, 1, 2, \dots \rbrace$$

$$E[X] = \lambda \qquad \vert{} \qquad \text{Var}(X) = \lambda$$

> **¿De dónde sale $e^{-\lambda}$?** La distribución de Poisson nace matemáticamente como el **límite de una Binomial** cuando divides un intervalo en infinitos sub-intervalos ($n \to \infty$) y la probabilidad de éxito en cada instante se vuelve minúscula ($p = \frac{\lambda}{n} \to 0$). Al tomar ese límite aparece de forma natural la **constante de Euler**:
> $$e = \lim_{n \to \infty} \left(1 + \frac{1}{n}\right)^n \approx 2.7182818...$$
> En la fórmula, $e^{-\lambda} = \frac{1}{e^\lambda}$ representa exactamente **$P(X = 0)$** (la probabilidad de que ocurran cero eventos) y actúa como el factor normalizador que garantiza que todas las probabilidades sumen $1$.

* **Ejemplo manual (Tráfico de peticiones críticas en un servidor)**:
  - **Cómo llegan los datos:** Al revisar los logs de monitoreo de los últimos $60$ minutos (`[3, 5, 4, 2, 6, 4, ...]`), cuentas un total de $240$ peticiones críticas, por lo que la tasa media es $\lambda = \frac{240}{60} = 4$ peticiones/minuto.
  - **Pregunta:** ¿Cuál es la probabilidad de recibir exactamente $k = 6$ peticiones en el próximo minuto?
  - **Paso 1 (Desglose de piezas):**
    - $\lambda^k = 4^6 = 4,096$
    - $k! = 6! = 6 \times 5 \times 4 \times 3 \times 2 \times 1 = 720$
    - $e^{-\lambda} = e^{-4} = \frac{1}{e^4} \approx \frac{1}{(2.71828)^4} = \frac{1}{54.5982} \approx 0.018316$ 
    > (representa $P(X = 0)$, la probabilidad de 0 peticiones)
  - **Paso 2 (Cálculo final):**

$$P(X = 6) = \frac{4^6 e^{-4}}{6!} = \frac{4,096 \times 0.018316}{720} \approx 0.1042 \quad \text{(es decir, } 10.4\text{\%)}$$

* **Conclusión práctica**: Con $\lambda = 4$, la desviación estándar es $\sigma = \sqrt{4} = 2$ peticiones/min. Recibir $6$ peticiones (solo $+1\sigma$ por encima de la media) ocurre el 10.4% de los minutos, por lo que **no** justifica disparar una alerta de ataque DDoS (para un umbral de alerta al 1% necesitarías $k \ge 10$ peticiones/min).

```python
import numpy as np
import scipy.stats as stats

# 1. Datos crudos: conteo de peticiones por minuto durante 1 hora (60 mediciones)
logs_minuto = np.array([3, 5, 4, 2, 6, 4] * 10)  # Suma = 240 peticiones en 60 min
lam = logs_minuto.mean()                         # Tasa media lambda = 240 / 60 = 4.0

# 2. Probabilidades teóricas Poisson(lambda=4) (en scipy, lambda se pasa como 'mu')
prob_exacta_6 = stats.poisson.pmf(6, mu=lam)     # PMF: P(X = 6) = 0.1042 (10.4%)
prob_al_menos_6 = stats.poisson.sf(5, mu=lam)    # SF (cola derecha): P(X > 5) = P(X >= 6) = 0.2149 (21.5%)
umbral_alerta_99 = stats.poisson.ppf(0.99, mu=lam)  # PPF (inversa CDF): percentil 99 -> 9.0 (el 99% de los minutos normales tendrán 9 o menos peticiones) -> (alerta si X >= 10)

# 3. Simulación (RVS) del tráfico esperado en los próximos 10 minutos
proximos_10_min = stats.poisson.rvs(mu=lam, size=10, random_state=42)
```

---

## 4. Distribuciones Continuas (PDF)

Modelan variables que pueden tomar cualquier valor real (con decimales) dentro de un intervalo. En variables continuas, la probabilidad de un punto exacto es siempre cero ($P(X = x) = 0$); las probabilidades se calculan como el **área bajo la curva** de la Función de Densidad (PDF) entre dos puntos usando la Función de Distribución Acumulada (CDF): $P(a \le X \le b) = F(b) - F(a) = \int_a^b f(x)\,dx$.


![Distribuciones Continuas: Uniforme, Normal y Exponencial](assets/distribuciones_continuas.png)

- **Cómo leer la notación (Leyenda rápida)**:
  - $f(x)$ y $F(x)$: $f(x)$ es la **Función de Densidad (PDF)** (marca la altura relativa de la curva en $x$, **no** es una probabilidad directa y puede ser $> 1$); $F(x) = P(X \le x)$ es la **Función de Distribución Acumulada (CDF)** (el área acumulada a la izquierda de $x$, siempre entre $0$ y $1$).
  - $[a, b]$: **Intervalo cerrado** continuo desde el límite inferior $a$ hasta el límite superior $b$.
  - $\mu$, $\sigma$ y $\sigma^2$: **Media poblacional** ($\mu$), **desviación estándar** ($\sigma$) y **varianza** ($\sigma^2$) de la distribución teórica.
  - $Z$: **Puntaje estándar (*Z-score*)**, indica a cuántas desviaciones estándar $\sigma$ se encuentra un dato $X$ respecto a su media $\mu$.
  - $\beta = \frac{1}{\lambda}$: **Parámetro de escala** en la Exponencial; mientras $\lambda$ es la *tasa* de eventos por unidad de tiempo (ej. $4$ tickets/hora), $\beta = 1/\lambda$ es el *tiempo promedio* entre eventos ($0.25$ horas $= 15$ min).



### Distribución Uniforme Continua ( $\mathcal{U}(a, b)$ )

- **Para qué sirve**: Modela fenómenos donde todos los valores dentro de un intervalo $[a, b]$ tienen exactamente la misma densidad de probabilidad (un rectángulo perfecto de base $b - a$ y altura $\frac{1}{b - a}$).
- **Cuándo usarla**: Generación de números pseudoaleatorios (`np.random.uniform`), errores de redondeo/cuantización, tiempos de espera cuando un proceso se ejecuta en ciclos fijos sin sincronización, o simulaciones Monte Carlo sin información previa.
- **Cómo interpretarla**: La probabilidad de caer en cualquier subintervalo $[c, d]$ dentro de $[a, b]$ depende únicamente de su longitud relativa: $P(c \le X \le d) = \frac{d - c}{b - a}$.

$$f(x) = \frac{1}{b - a} \quad \text{para } a \le x \le b \qquad \vert{} \qquad F(x) = \frac{x - a}{b - a}$$

$$E[X] = \frac{a + b}{2} \qquad \vert{} \qquad \text{Var}(X) = \frac{(b - a)^2}{12}$$

- **Ejemplo manual (Tiempo de espera de un proceso programado)**:
  - **Cómo llegan los datos:** Un *cron job* sincroniza la base de datos exactamente cada $10$ minutos ($a = 0$, $b = 10$). Al registrar el tiempo que esperan $500$ usuarios que guardan cambios en momentos aleatorios (`[1.4, 8.7, 4.2, 9.5, ...]`), los valores se reparten de forma plana entre $0$ y $10$ minutos.
  - **Pregunta:** ¿Cuál es la probabilidad de que un usuario espere **entre $2$ y $5$ minutos**?
  - **Cálculo:** La densidad constante es $f(x) = \frac{1}{10 - 0} = 0.10$. El área del subintervalo $[2, 5]$ es:

$$P(2 \le X \le 5) = F(5) - F(2) = \frac{5 - 2}{10 - 0} = \frac{3}{10} = 0.30 \quad \text{(es decir, } 30.0\text{\%)}$$

- **Conclusión práctica**: La espera media es $E\left[X\right] = \frac{0 + 10}{2} = 5$ minutos y su desviación estándar es $\sigma = \sqrt{\frac{(10 - 0)^2}{12}} \approx 2.89$ minutos. Cualquier ventana de 3 minutos dentro del ciclo tiene exactamente un 30% de probabilidad.

```python
import scipy.stats as stats

# En scipy.stats.uniform, 'loc' es el inicio (a) y 'scale' es el ancho (b - a)
a, b = 0, 10
ancho = b - a

prob_entre_2_y_5 = stats.uniform.cdf(5, loc=a, scale=ancho) - stats.uniform.cdf(2, loc=a, scale=ancho)  # 0.30
percentil_90 = stats.uniform.ppf(0.90, loc=a, scale=ancho)  # 9.0 minutos
simulacion_esperas = stats.uniform.rvs(loc=a, scale=ancho, size=5, random_state=42)
```


### Distribución Normal o Gaussiana ( $\mathcal{N}(\mu, \sigma^2)$ )

* **Para qué sirve**: Describe fenómenos naturales y errores de medición donde los valores se agrupan simétricamente alrededor de la media $\mu$ con dispersión $\sigma$.
* **Cuándo usarla**: Residuos de modelos de regresión lineal, alturas/pesos, ruido de sensores y distribución de promedios muestrales cuando $n$ es grande (Teorema Central del Límite).
* **Cómo interpretarla**: Cualquier variable Normal $X \sim \mathcal{N}(\mu, \sigma^2)$ se transforma a la Normal Estándar $Z \sim \mathcal{N}(0, 1)$ mediante tipificación. Sigue la regla empírica (68-95-99.7): aproximadamente el 68.27% de los datos cae en $\mu \pm 1\sigma$, el 95.45% en $\mu \pm 2\sigma$ y el 99.73% en $\mu \pm 3\sigma$.

$$f(x) = \frac{1}{\sigma \sqrt{2\pi}} \exp\left(-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2\right) \qquad \vert{} \qquad Z = \frac{X - \mu}{\sigma}$$

$$E[X] = \mu \qquad \vert{} \qquad \text{Var}(X) = \sigma^2$$


* **Ejemplo manual** (Latencia de respuesta de una API): 
- **Cómo llegan los datos**: Monitorizas $10,000$ peticiones HTTP ( `[192.4, 215.1, 178.9, 241.0, ...]` ), cuya distribución tiene forma de campana simétrica (es decir, **distribución normal**) con media $\mu = 200\text{ ms}$ y desviación estándar $\sigma = 25\text{ ms}$.
- **Pregunta**: ¿Qué porcentaje de peticiones tarda más de $250\text{ ms}$ (incumpliendo el SLA)?
- **Paso 1 (Tipificación a $Z$)**:
$$z = \frac{250 - 200}{25} = +2.0$$
- **Paso 2 (Lectura de cola)**: Por la regla empírica, el 95.45% de los datos cae dentro de $\pm 2\sigma$, dejando un 4.55% repartido simétricamente entre ambas colas; solo en la cola derecha ($Z > +2.0$) queda exactamente la mitad: $\frac{4.55\%}{2} \approx 2.28\%$.
- **Conclusión práctica**: Solo el 2.28% de las peticiones superan los $250\text{ ms}$ (y el percentil 95 de latencia, donde $z_{0.95} \approx 1.645$, se ubica en $200 + 1.645(25) = 241.1\text{ ms}$).

```python
import numpy as np
import scipy.stats as stats

# 1. Datos crudos simulados: 10,000 latencias en ms
rng = np.random.default_rng(42)
latencias = rng.normal(loc=200, scale=25, size=10_000)
mu, sigma = latencias.mean(), latencias.std(ddof=1)  # ~200 ms, ~25 ms

# 2. Cálculos teóricos sobre N(200, 25^2)
prob_mayor_250 = stats.norm.sf(250, loc=200, scale=25)         # SF: P(X > 250) = 0.02275 (2.28%)
prob_entre_175_225 = (
  stats.norm.cdf(225, loc=200, scale=25)
  - stats.norm.cdf(175, loc=200, scale=25)
)                                                              # P(175 <= X <= 225) = 0.6827 (68.3%)
p95_latencia = stats.norm.ppf(0.95, loc=200, scale=25)         # PPF: percentil 95 = 241.12 ms
```

### Distribución Exponencial ( $\text{Exp}(\lambda)$ )

* **Para qué sirve**: Modela el tiempo de espera continuo hasta que ocurre el próximo evento en un proceso de Poisson con tasa constante $\lambda$. (Es la contraparte continua de Poisson: Poisson cuenta cuántos eventos ocurren en un tiempo fijo; la Exponencial mide cuánto tiempo pasa entre un evento y el siguiente).
* **Cuándo usarla**: Tiempo entre llegadas de clientes, duración de llamadas de soporte, o tiempo hasta el fallo de un componente (survival analysis / fiabilidad).
* **Cómo interpretarla**: Tiene la propiedad única de falta de memoria ($P(X > s + t \mid X > s) = P(X > t)$): el tiempo que ya llevas esperando sin que ocurra el evento no reduce ni aumenta la probabilidad de cuánto falta por esperar. 

$$f(x) = \lambda e^{-\lambda x} \quad (x \ge 0) \qquad \vert{} \qquad F(x) = P(X \le x) = 1 - e^{-\lambda x}$$

$$E\left[X\right] = \frac{1}{\lambda} \qquad \vert{} \qquad \text{Var}(X) = \frac{1}{\lambda^2}$$

> Ojo en Python (`scipy.stats.expon`): scipy no recibe la tasa $\lambda$ directamente, sino el parámetro de escala scale, que es la media $\beta = \frac{1}{\lambda}$. Si llegan $\lambda = 4$ eventos/hora, debes pasar scale=1/4 (0.25).

* **Ejemplo manual** (Tiempo entre tickets de soporte): 
- **Cómo llegan los datos**: En un sistema de soporte donde entran en promedio $\lambda = 4$ tickets por hora, mides los minutos transcurridos entre cada ticket consecutivo (`[4.2, 22.8, 11.5, 2.1, ...]`), obteniendo una media de $E\left[X\right] = \frac{1}{4} = 0.25\text{ horas}$ ($15\text{ minutos}$).
- **Pregunta**: Acaba de entrar un ticket; ¿cuál es la probabilidad de que el próximo llegue en menos de $6\text{ minutos}$ ($x = \frac{6}{60} = 0.1\text{ horas}$)?
- **Cálculo usando la CDF** ($F(x) = 1 - e^{-\lambda x}$):

$$P(X \le 0.1) = 1 - e^{-4 \times 0.1} = 1 - e^{-0.4} \approx 1 - 0.6703 = 0.3297 \quad (33.0\%)$$

- **Conclusión práctica**: Aunque el promedio entre tickets es de $15\text{ minutos}$, la distribución Exponencial es fuertemente asimétrica a la derecha: un 33.0% de los tickets llegarán en menos de $6\text{ minutos}$ (agrupándose en ráfagas cortas), mientras que ocasionalmente habrá pausas largas.

```python
import scipy.stats as stats

lam = 4              # Tasa: 4 tickets por hora
media_horas = 1 / lam  # Scale = 0.25 horas (15 minutos)

prob_antes_6min = stats.expon.cdf(0.1, scale=media_horas)   # P(X <= 0.1 h) = 0.3297 (33.0%)
prob_mas_de_30min = stats.expon.sf(0.5, scale=media_horas)  # P(X > 0.5 h)  = 0.1353 (13.5%)
mediana_espera = stats.expon.ppf(0.50, scale=media_horas)   # 0.1733 h (~10.4 min, menor que la media!)
```

---

## 5. Distribuciones Muestrales (Base de la Inferencia)

Son distribuciones teóricas derivadas de muestras extraídas de poblaciones normales que permiten construir intervalos de confianza y contrastes de hipótesis. Sus formas exactas dependen de los **grados de libertad ($\nu$)**, que representan el número de piezas de información independientes disponibles para estimar un parámetro tras imponer restricciones (por ejemplo, al calcular la varianza muestral $s^2$, perdemos $1$ grado de libertad porque la media $\bar{x}$ ya fija la suma de los datos, quedando $\nu = n - 1$).

![Distribuciones Muestrales: Chi-cuadrado, t de Student y F de Snedecor](assets/distribuciones_muestrales.png)

- **Cómo leer la notación (Leyenda rápida)**:
- $\nu$ (nu) o $\text{gl}$ (`df` en Python): **Grados de libertad** (*degrees of freedom*). Controlan la forma y el grosor de las colas de la distribución.
- $\alpha$ (alfa): **Nivel de significancia** (probabilidad de error Tipo I que toleramos en las colas, típicamente $\alpha = 0.05$, es decir, 5%).
- **Valor crítico ($t_{\text{crit}}, \chi^2_{\text{crit}}, F_{\text{crit}}$):** El umbral numérico en el eje horizontal que separa la zona "normal" de la zona de rechazo en la cola (se obtiene con `.ppf()`).
- $s$ y $s^2$: **Desviación estándar muestral** y **varianza muestral** (calculadas con $n - 1$ en el denominador: `ddof=1`).

| Distribución | Cómo se construye | Forma y parámetros | Para qué se usa en Data Science |
|:---|:---|:---|:---|
| Chi-cuadrado ($\chi^2_\nu$) | Suma de los cuadrados de $\nu$ variables Normales estándar independientes: $\sum_{i=1}^\nu Z_i^2$. | Asimétrica positiva ($x \ge 0$). Se vuelve más simétrica al crecer $\nu$. | Pruebas de independencia entre variables categóricas (tablas de contingencia), bondad de ajuste y feature selection (chi2). |
| $t$ de Student ($t_\nu$) | Cociente entre una Normal estándar y la raíz de una $\chi^2_\nu$ dividida por $\nu$: $\frac{Z}{\sqrt{\chi^2_\nu / \nu}}$. | Simétrica centrada en $0$, pero con colas más pesadas que $\mathcal{N}(0,1)$. Para $\nu \ge 30$ es prácticamente idéntica a la Normal. | Inferencia sobre medias cuando la desviación poblacional $\sigma$ es desconocida y se estima con $s$ (especialmente con $n < 30$), y significancia de coeficientes en regresión.|
| $F$ de Snedecor ($F_{\nu_1, \nu_2}$) | Cociente de dos variables $\chi^2$ independientes divididas por sus respectivos grados de libertad: $\frac{\chi^2_{\nu_1}/\nu_1}{\chi^2_{\nu_2}/\nu_2}$. | Asimétrica positiva ($x \ge 0$) con dos parámetros: $\nu_1$ (numerador) y $\nu_2$ (denominador). | Comparar varianzas entre dos grupos, Análisis de Varianza (ANOVA) y prueba $F$ global de significancia en Regresión Lineal. |

```python
# Valores críticos bilaterales al 95% de confianza (alfa = 0.05 -> 0.025 en cada cola)
z_crit = stats.norm.ppf(0.975)          # 1.960 (Normal estándar)
t_crit_5 = stats.t.ppf(0.975, df=5)     # 2.571 (Muestra pequeña: colas mucho más anchas)
t_crit_30 = stats.t.ppf(0.975, df=30)   # 2.042 (Ya muy cerca de 1.960)
chi2_crit = stats.chi2.ppf(0.95, df=4)  # 9.488 (Cola derecha al 95% con 4 gl)
```

### Distribución Chi-cuadrado ( $\chi^2_\nu$ )

- **Para qué sirve**: Mide cuánto se alejan las frecuencias observadas en tus datos respecto a las frecuencias que esperarías si no existiera relación alguna entre variables (o si los datos siguieran una distribución teórica).
- **Cuándo usarla**: Pruebas de independencia $\chi^2$ en tablas de contingencia (ej. ¿el *churn* depende del método de pago?), pruebas de bondad de ajuste y selección de variables categóricas en Machine Learning (`SelectKBest(chi2)`).
- **Cómo interpretarla**: Como suma cuadrados ($\sum Z_i^2$), nunca es negativa ($\chi^2 \ge 0$). Un valor cercano a $0$ indica coincidencia casi exacta con lo esperado; un valor grande (por encima del umbral crítico $\chi^2_{\text{crit}}$ en la cola derecha) indica discrepancia significativa. Su media es $E\left[X\right] = \nu$ y su varianza es $\text{Var}(X) = 2\nu$.

$$\chi^2 = \sum_{i=1}^{k} \frac{(O_i - E_i)^2}{E_i} \qquad \vert{} \qquad \nu = (\text{filas} - 1)(\text{columnas} - 1)$$

- **Ejemplo manual (Bondad de ajuste en un dado de 6 caras)**:
  - **Cómo llegan los datos:** Lanzas un dado $N = 60$ veces para comprobar si está cargado y obtienes los conteos observados por cara: `O = [8, 9, 10, 11, 8, 14]`.
  - **Frecuencia esperada ($E_i$):** Si el dado es justo, cada una de las $k = 6$ caras debería salir $E_i = \frac{60}{6} = 10$ veces.
  - **Cálculo del estadístico $\chi^2$ con $\nu = 6 - 1 = 5$ grados de libertad:**

  $$\chi^2 = \frac{(8-10)^2}{10} + \frac{(9-10)^2}{10} + \frac{(10-10)^2}{10} + \frac{(11-10)^2}{10} + \frac{(8-10)^2}{10} + \frac{(14-10)^2}{10}$$

  $$\chi^2 = \frac{4 + 1 + 0 + 1 + 4 + 16}{10} = \frac{26}{10} = 2.60$$

  - **Conclusión práctica**: Para $\nu = 5$ y un nivel de significancia $\alpha = 0.05$, el umbral crítico de cola derecha es $\chi^2_{\text{crit}} = 11.07$. Como nuestro valor observado ($2.60$) está muy por debajo de $11.07$ (*p-valor* $= 0.761$), la variación observada es perfectamente compatible con el azar: no hay evidencia de que el dado esté trucado.

```python
import numpy as np
import scipy.stats as stats

observados = np.array([8, 9, 10, 11, 8, 14])
esperados = np.full(6, 10)  # [10, 10, 10, 10, 10, 10]

chi2_stat, p_valor = stats.chisquare(f_obs=observados, f_exp=esperados)  # chi2 = 2.60, p = 0.761
chi2_crit = stats.chi2.ppf(0.95, df=5)                                 # Umbral crítico = 11.0705
```


### Distribución $t$ de Student ( $t_\nu$ )

- **Para qué sirve**: Estima y evalúa medias poblacionales ( $\mu$ ) cuando no conocemos la desviación estándar real de la población ( $\sigma$ ) y debemos sustituirla por la desviación estándar de nuestra muestra ( $s$ ).
- **Cuándo usarla**: Pruebas $t$ de una muestra, comparación de medias entre dos grupos (A/B testing con muestras pequeñas), construcción de intervalos de confianza para la media y evaluación individual de cada coeficiente $\beta_j$ en una Regresión Lineal (`t-stat` en `statsmodels`).
- **Cómo interpretarla**: Al dividir entre $s$ (que varía de muestra en muestra) en lugar de la constante $\sigma$, introducimos incertidumbre adicional. Por eso la distribución $t$ tiene colas más anchas que la Normal estándar $\mathcal{N}(0, 1)$, exigiendo valores críticos más altos para declarar significancia cuando $n$ es pequeño. A medida que $\nu = n - 1$ crece ($\nu \ge 30$), $s$ converge a $\sigma$ y la curva $t_\nu$ se funde con $\mathcal{N}(0, 1)$.

$$t = \frac{\bar{x} - \mu_0}{s / \sqrt{n}} \qquad \vert{} \qquad \nu = n - 1$$

- **Ejemplo manual (Tiempo de onboarding en una app)**:
  - **Cómo llegan los datos:** Un equipo afirma que el tiempo medio de registro es $\mu_0 = 10\text{ minutos}$. Mides una muestra piloto de $n = 9$ usuarios nuevos (``[11, 13, 10, 12, 14, 11, 12, 13, 12]``), obteniendo una media muestral $\bar{x} = 12\text{ min}$ y una desviación muestral $s = 1.225\text{ min}$.
  - **Cálculo del estadístico $t$ con $\nu = 9 - 1 = 8$ grados de libertad**:
  
  $$t = \frac{12 - 10}{1.225 / \sqrt{9}} = \frac{2}{1.225 / 3} = \frac{2}{0.4083} \approx +4.90$$
  
  - **Conclusión práctica**: Con $\nu = 8$ y confianza del 95% bilateral ($\alpha = 0.05 \rightarrow 0.025$ en cada cola), el valor crítico es $t_{\text{crit}} = \pm 2.306$ (notablemente más exigente que el $\pm 1.960$ de la Normal). Como $t = 4.90 > 2.306$ (p-valor $= 0.0012$), el retraso es estadísticamente significativo.

```python
import numpy as np
import scipy.stats as stats

tiempos = np.array([11, 13, 10, 12, 14, 11, 12, 13, 12])
n = len(tiempos)
x_bar = tiempos.mean()          # 12.0
s = tiempos.std(ddof=1)         # 1.2247...

# Cálculo manual vs scipy
t_manual = (x_bar - 10) / (s / np.sqrt(n))               # 4.8989...
t_stat, p_valor = stats.ttest_1samp(tiempos, popmean=10) # t = 4.8989, p = 0.0012
t_crit_8 = stats.t.ppf(0.975, df=n - 1)                  # 2.3060 (vs 1.9600 de Z)
```


### Distribución $F$ de Snedecor ( $F_{\nu_1, \nu_2}$ )

- **Para qué sirve**: Compara simultáneamente dos fuentes de variabilidad (varianzas) mediante su cociente.
- **Cuándo usarla**: Análisis de Varianza (ANOVA de un factor para comparar 3 o más medias a la vez), prueba global de significancia de un modelo de Regresión Lineal (``F-statistic`` en ``statsmodels``, que compara la varianza explicada por el modelo contra la varianza residual) y prueba de igualdad de varianzas entre dos muestras.
- **Cómo interpretarla**: Si dos grupos tienen exactamente la misma varianza real ($\sigma_1^2 = \sigma_2^2$), el cociente de sus varianzas muestrales rondará el valor $1$. Cuanto más se aleje $F$ por encima de $1$ (superando el umbral $F_{\text{crit}}$ en la cola derecha), mayor evidencia existe de que las varianzas son distintas (o de que las medias de los grupos difieren significativamente en ANOVA).

$$F = \frac{s_1^2}{s_2^2} \quad \text{(comparación de 2 varianzas)} \qquad \text{o} \qquad F = \frac{\text{Varianza entre grupos (explicada)}}{\text{Varianza dentro de grupos (residual)}}$$

- **Ejemplo manual (Estabilidad de tiempos de entrega entre dos proveedores)**:
  - **Cómo llegan los datos:** Evalúas la consistencia de dos APIs de pago. 
    - El Proveedor A ($n_1 = 11$ pruebas, $\nu_1 = 10$) presenta una varianza muestral $s_1^2 = 36\text{ ms}^2$. 
    - El Proveedor B ($n_2 = 16$ pruebas, $\nu_2 = 15$) presenta $s_2^2 = 12\text{ ms}^2$.
  - **Cálculo del estadístico $F_{\nu_1, \nu_2} = F_{10, 15}$** (se coloca la varianza mayor en el numerador):
  
  $$F = \frac{s_1^2}{s_2^2} = \frac{36}{12} = 3.00$$
  
  - **Conclusión práctica**: Para $\nu_1 = 10$ y $\nu_2 = 15$ al 95% de confianza en cola derecha ($\alpha = 0.05$), el valor crítico es $F_{\text{crit}} = 2.544$. Como nuestro cociente observado ($F = 3.00 > 2.544$, p-valor $= 0.0268$) supera el umbral, concluimos que el Proveedor A es significativamente más errático e inestable que el Proveedor B.

```python
import scipy.stats as stats

s1_cuadrado, df1 = 36.0, 10  # Proveedor A (n1 = 11 -> gl1 = 10)
s2_cuadrado, df2 = 12.0, 15  # Proveedor B (n2 = 16 -> gl2 = 15)

f_stat = s1_cuadrado / s2_cuadrado             # 3.00
f_crit = stats.f.ppf(0.95, dfn=df1, dfd=df2)   # 2.5437
p_valor = stats.f.sf(f_stat, dfn=df1, dfd=df2) # 0.0268 (< 0.05 -> varianzas distintas)
```


---

## 6. Teorema Central del Límite (TCL) y Ley de los Grandes Números (LGN)

![Teorema Central del Límite](assets/teorema_central_limite.png)

Ambos teoremas explican por qué podemos hacer inferencia estadística sobre poblaciones desconocidas a partir de una sola muestra, pero responden a preguntas distintas:

* **Ley de los Grandes Números (LGN) — *Estabilidad del promedio***:
    * **Qué dice**: A medida que aumenta el tamaño de la muestra ($n \to \infty$), la media muestral $\bar{x}_n$ converge con probabilidad $1$ hacia la verdadera media poblacional $\mu$.
    * **Conclusión práctica**: Un casino siempre gana a largo plazo aunque pierda en unas pocas jugadas; en simulación Monte Carlo o A/B testing, necesitas suficiente $n$ para que el ruido aleatorio se cancele.
* **Teorema Central del Límite (TCL) — *Forma de la distribución de las medias***:
    * **Qué dice**: Si extraes muestras aleatorias de tamaño $n$ suficientemente grande ($n \ge 30$ como regla práctica) de cualquier población con media $\mu$ y varianza finita $\sigma^2$ (sin importar si la población original es sesgada, uniforme o bimodal), la distribución de las medias muestrales $\bar{X}$ seguirá aproximadamente una distribución Normal:

    $$\bar{X} \xrightarrow{d} \mathcal{N}\left(\mu,\ \frac{\sigma^2}{n}\right) \qquad \implies \qquad \text{Error Estándar } (SE) = \frac{\sigma}{\sqrt{n}}$$

* **Cómo interpretarlo y a qué conclusión llegar**:
    * **Distinción vital ($s$ vs. $SE$)**: La desviación estándar ($s$) mide cuánto varían los individuos entre sí; el Error Estándar ($SE$) mide cuánto varía el promedio de una muestra respecto al verdadero promedio poblacional.
    * **El coste cuadrático de la precisión**: Como $n$ está dentro de una raíz cuadrada ($\sqrt{n}$), para reducir el error estándar a la mitad necesitas cuadruplicar ($4\times$) el tamaño de la muestra.
* **Ejemplo manual**: El gasto por pedido en un e-commerce es fuertemente asimétrico con $\mu = 50\text{ EUR}$ y $\sigma = 30\text{ EUR}$. Si analizas lotes de $n = 100$ pedidos:
    * El promedio esperado del lote es $\mu_{\bar{X}} = 50\text{ EUR}$.
    * El Error Estándar del promedio del lote es:

    $$SE = \frac{30}{\sqrt{100}} = \frac{30}{10} = 3\text{ EUR}$$

* **Conclusión práctica**: Aunque un cliente individual puede gastar $5\text{ EUR}$ o $200\text{ EUR}$, el promedio de un lote de $100$ pedidos sigue una campana Normal donde el 95% de los lotes tendrá un ticket medio entre $50 - 2(3) = 44\text{ EUR}$ y $50 + 2(3) = 56\text{ EUR}$.

```python
rng = np.random.default_rng(42)

# Población fuertemente asimétrica (Exponencial con media = 50)
poblacion = rng.exponential(scale=50, size=100_000)

# Extraemos 5,000 muestras de tamaño n = 100 y calculamos sus medias
medias_muestrales = [rng.choice(poblacion, size=100).mean() for _ in range(5_000)]

se_teorico = 50 / np.sqrt(100)              # 5.00
se_empirico = np.std(medias_muestrales)     # ~4.98
```

---

## 🎨 Regenerar Visualizaciones

Para generar o actualizar las imágenes de la carpeta `assets/`, ejecuta desde la raíz del repositorio:

```bash
python 05_cheatsheets/02_probabilidad_y_distribuciones/plots.py
```