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

Modelan variables aleatorias que toman valores enteros contables ($k \in \{0, 1, 2, \dots\}$). La Función de Masa de Probabilidad (PMF) entrega directamente la probabilidad exacta de observar $k$: $P(X = k)$.

### Distribución de Bernoulli ($\text{Bernoulli}(p)$)

* **Para qué sirve**: Modela un único experimento binario con dos resultados posibles: éxito ($1$) con probabilidad $p$, o fracaso ($0$) con probabilidad $q = 1 - p$.
* **Cuándo usarla**: Para representar una observación individual en clasificación binaria o un ensayo aislado de un A/B test.
* **Cómo interpretarla**: Su esperanza es directamente la probabilidad de éxito $p$, y su varianza alcanza el máximo cuando $p = 0.50$ ($\text{Var}(X) = 0.25$, máxima incertidumbre).

$$P(X = k) = p^k (1 - p)^{1 - k}, \quad k \in \{0, 1\}$$

$$E[X] = p \qquad \vert{} \qquad \text{Var}(X) = p(1 - p)$$


### Distribución Binomial ($\text{Binomial}(n, p)$)

* **Para qué sirve**: Calcula la probabilidad de obtener exactamente $k$ éxitos en $n$ ensayos de Bernoulli independientes con probabilidad constante $p$.
* **Cuándo usarla**: Número de clics en $n$ impresiones, piezas defectuosas en un lote de tamaño $n$, o usuarios que convierten en una muestra fija.
* **Cómo interpretarla**: Si $n \cdot p \ge 10$ y $n(1 - p) \ge 10$, la Binomial se aproxima muy bien mediante una distribución Normal $\mathcal{N}(np, np(1-p))$.

$$P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}, \quad k \in \{0, 1, \dots, n\}$$

$$E[X] = np \qquad \vert{} \qquad \text{Var}(X) = np(1 - p)$$

* **Ejemplo manual**: Un correo de campaña tiene una tasa histórica de apertura $p = 0.20$. Si lo envías a $n = 10$ clientes independientes, ¿cuál es la probabilidad de que lo abran exactamente $k = 3$?

$$P(X = 3) = \binom{10}{3} (0.20)^3 (0.80)^7 = 120 \times 0.008 \times 0.2097 \approx 0.2013 \quad (20.1\%)$$

* **Conclusión práctica:** El valor esperado es $E(X) = 10 \times 0.20 = 2$ aperturas, y observar $3$ aperturas tiene una probabilidad del $20.1\%$, totalmente dentro de la variación aleatoria normal.


```python
import scipy.stats as stats

n, p = 10, 0.20
prob_exacta_3 = stats.binom.pmf(3, n, p)       # 0.201326...
prob_hasta_3 = stats.binom.cdf(3, n, p)        # P(X <= 3) = 0.8791...
prob_mas_de_3 = 1 - stats.binom.cdf(3, n, p)   # P(X > 3)  = 0.1208...
```

### Distribución de Poisson ($\text{Poisson}(\lambda)$)

* **Para qué sirve**: Modela el número de veces que ocurre un evento raro en un intervalo fijo de tiempo, área o volumen, dada una tasa media constante $\lambda$.
* **Cuándo usarla**: Tickets de soporte recibidos por hora, caídas de un servidor al mes, llamadas en un call center o llegadas de clientes.
* **Cómo interpretarla**: Su propiedad distintiva es la equidispersión: la media y la varianza son iguales ($E[X] = \text{Var}(X) = \lambda$). Si en tus datos reales la varianza es mucho mayor que la media, existe sobredispersión (y conviene usar Binomial Negativa).

$$P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \quad k \in \{0, 1, 2, \dots\}$$

$$E[X] = \lambda \qquad \vert{} \qquad \text{Var}(X) = \lambda$$

* **Ejemplo manual**: Un servidor recibe en promedio $\lambda = 4$ peticiones críticas por minuto. ¿Cuál es la probabilidad de recibir exactamente $k = 6$ peticiones en un minuto?

$$P(X = 6) = \frac{4^6 e^{-4}}{6!} = \frac{4096 \times 0.018316}{720} \approx 0.1042 \quad (10.4\%)$$

* **Conclusión práctica**: Con $\lambda = 4$, la desviación estándar es $\sqrt{4} = 2$ peticiones/min. Recibir $6$ peticiones ocurre el $10.4\%$ de las veces, por lo que no indica una anomalía ni un ataque DDoS.

```python
lam = 4
prob_6 = stats.poisson.pmf(6, mu=lam)          # 0.104195...
prob_al_menos_6 = stats.poisson.sf(5, mu=lam)  # P(X >= 6) = 1 - P(X <= 5) = 0.2148...
```

---

## 4. Distribuciones Continuas (PDF)

Modelan variables que pueden tomar cualquier valor real dentro de un intervalo. En variables continuas, la probabilidad de un punto exacto es siempre cero ($P(X = x) = 0$); las probabilidades se calculan como el área bajo la curva de la Función de Densidad (PDF) entre dos puntos usando la Función de Distribución Acumulada (CDF): $P(a \le X \le b) = F(b) - F(a)$.


### Distribución Uniforme Continua ($\mathcal{U}(a, b)$)

* **Para qué sirve**: Modela fenómenos donde todos los valores dentro de un intervalo $[a, b]$ tienen exactamente la misma densidad de probabilidad.
* **Cuándo usarla**: Generación de números pseudoaleatorios, errores de redondeo o simulaciones Monte Carlo sin información previa.

$$f(x) = \frac{1}{b - a} \quad \text{para } a \le x \le b$$

$$E[X] = \frac{a + b}{2} \qquad \vert{} \qquad \text{Var}(X) = \frac{(b - a)^2}{12}$$


### Distribución Normal o Gaussiana ($\mathcal{N}(\mu, \sigma^2)$)

* **Para qué sirve**: Describe fenómenos naturales y errores de medición donde los valores se agrupan simétricamente alrededor de la media $\mu$ con dispersión $\sigma$.
* **Cuándo usarla**: Residuos de regresión, alturas, errores de sensores y cualquier promedio muestral cuando $n$ es grande.
* **Cómo interpretarla**: Cualquier variable Normal $X \sim \mathcal{N}(\mu, \sigma^2)$ se puede transformar a la Normal Estándar $Z \sim \mathcal{N}(0, 1)$ mediante tipificación para consultar probabilidades universales.

$$f(x) = \frac{1}{\sigma \sqrt{2\pi}} \exp\left(-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2\right) \qquad \vert{} \qquad Z = \frac{X - \mu}{\sigma}$$

* **Ejemplo manual**: Los tiempos de carga de una API siguen una distribución Normal con $\mu = 200\text{ ms}$ y $\sigma = 25\text{ ms}$. ¿Qué porcentaje de peticiones tarda más de $250\text{ ms}$?

$$z = \frac{250 - 200}{25} = +2.0$$

* Por la regla empírica, el $95.45\%$ cae dentro de $\pm 2\sigma$, dejando un $4.55\%$ repartido entre ambas colas; solo en la cola derecha ($Z > +2.0$) queda la mitad: $2.28\%$.

* **Conclusión práctica**: Solo $2.28\%$ de las peticiones superan los $250\text{ ms}$ (el percentil 95 de latencia está en $200 + 1.645(25) = 241.1\text{ ms}$).

```python
mu, sigma = 200, 25
prob_mayor_250 = stats.norm.sf(250, loc=mu, scale=sigma)  # 0.02275 (2.28%)
p95_latencia = stats.norm.ppf(0.95, loc=mu, scale=sigma)  # 241.12 ms (inversa de CDF)
```

### Distribución Exponencial ($\text{Exp}(\lambda)$)

* **Para qué sirve**: Modela el tiempo de espera continuo hasta que ocurre el próximo evento en un proceso de Poisson con tasa $\lambda$.
* **Cuándo usarla**: Tiempo entre llegadas de usuarios, duración de llamadas de soporte, tiempo hasta el fallo de un componente (survival analysis).
* **Cómo interpretarla**: Tiene la propiedad única de falta de memoria ($P(X > s + t \mid X > s) = P(X > t)$): el tiempo que ya llevas esperando no cambia la probabilidad de cuánto falta por esperar. (Nota: en scipy.stats.expon, el parámetro scale es la media $\beta = 1/\lambda$).

$$f(x) = \lambda e^{-\lambda x} \quad (x \ge 0) \qquad \vert{} \qquad F(x) = P(X \le x) = 1 - e^{-\lambda x}$$

$$E[X] = \frac{1}{\lambda} \qquad \vert{} \qquad \text{Var}(X) = \frac{1}{\lambda^2}$$

* **Ejemplo manual**: Si llegan $\lambda = 4$ tickets por hora, el tiempo medio entre tickets es $$E[X] = \frac{1}{4} = 0.25\text{ horas} \rightarrow 15\text{ min}$$

    ¿Cuál es la probabilidad de que el próximo ticket llegue en menos de $6\text{ min}$ ($0.1\text{ horas}$)?

$$P(X \le 0.1) = 1 - e^{-4 \times 0.1} = 1 - e^{-0.4} \approx 1 - 0.6703 = 0.3297 \quad (33.0\%)$$

```python
lam = 4  # 4 eventos por hora -> media = 1/4 = 0.25 horas
prob_antes_6min = stats.expon.cdf(0.1, scale=1/lam)  # 0.329679...
```

---

## 5. Distribuciones Muestrales (Base de la Inferencia)

Son distribuciones derivadas de muestras normales que permiten construir intervalos de confianza y contrastes de hipótesis. Sus formas dependen de los grados de libertad ($\nu$), que representan el número de piezas de información independientes disponibles para estimar un parámetro.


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

---

## 6. Teorema Central del Límite (TCL) y Ley de los Grandes Números (LGN)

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

* **Conclusión práctica**: Aunque un cliente individual puede gastar $5\text{ EUR}$ o $200\text{ EUR}$, el promedio de un lote de $100$ pedidos sigue una campana Normal donde el $95\%$ de los lotes tendrá un ticket medio entre $50 - 2(3) = 44\text{ EUR}$ y $50 + 2(3) = 56\text{ EUR}$.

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
python cheatsheets/02_probabilidad_y_distribuciones/plots.py
```