# Guía de Flujo de Trabajo: R Markdown y Reportes Visuales en GitHub

Esta guía documenta la arquitectura estándar y el procedimiento paso a paso para crear, compilar y publicar análisis estadísticos desarrollados en R Markdown (`.Rmd`) dentro de GitHub, asegurando que las tablas, ecuaciones y gráficos se rendericen de forma nativa sin depender de archivos `.html` externos.

---

## 1. Arquitectura de Directorios

Cada práctica o módulo temático debe vivir en su propia subcarpeta autocontenida para evitar colisiones entre archivos fuente, documentos compilados y recursos gráficos:

```text
02_math_and_stats/
└── multivariate-statistical-analysis-r/
    ├── README.md                          # Índice maestro del módulo
    ├── 01-outlier-detection/              # Módulo 1 (autocontenido)
    │   ├── outlier_analysis.Rmd           # Código fuente reproducible
    │   ├── outlier_analysis.md            # Reporte renderizado para GitHub
    │   └── outlier_analysis_files/        # Carpeta generada automáticamente con .png
    └── 02-segundo-analisis/               # Módulo 2 (autocontenido)
        ├── analisis_2.Rmd
        ├── analisis_2.md
        └── analisis_2_files/
```


## 2. Paso a Paso: Creación y Compilación   

### Paso 1: Crear la estructura y el archivo .Rmd desde PowerShell
Ubícate en la raíz del repositorio (Data_Science_Learning) y crea la subcarpeta junto con el archivo vacío usando -Force (crea los directorios intermedios si no existen):


```powershell
New-Item -Path "02_math_and_stats\multivariate-statistical-analysis-r\01-outlier-detection\outlier_analysis.Rmd" -Force
```
(Nota: Si la carpeta padre tenía un archivo marcador .gitkeep, elimínalo una vez que agregues contenido real)

### Paso 2: Configurar la cabecera YAML para GitHub
Abre el archivo .Rmd en RStudio o VS Code y utiliza github_document como formato de salida. Esto instruye a knitr para exportar Markdown compatible con GitHub (GFM) y extraer las figuras en alta resolución:

```yaml
---
title: "Título del Análisis"
subtitle: "Subtítulo descriptivo"
author: "Daniel Alejandro Lopez"
date: "`r format(Sys.Date(), '%Y-%m-%d')`"
output:
  github_document:
    toc: true
    toc_depth: 3
---
```

### Paso 3: Renderizar el documento (Knit)
Puedes compilar el documento de dos formas:

- Desde RStudio: Abre el archivo .Rmd y haz clic en el botón Knit en la barra superior.
- Desde la consola de R / terminal: Ejecuta directamente:

```r
rmarkdown::render("02_math_and_stats/multivariate-statistical-analysis-r/01-outlier-detection/outlier_analysis.Rmd")
```

**Resultado esperado en el directorio:**

1. `outlier_analysis.md`: Documento final con código, salidas de consola, tablas y enlaces relativos a las imágenes.
2. `outlier_analysis_files/figure-gfm/`: Carpeta creada automáticamente con cada gráfico guardado en formato .png. (Nota: Esta carpeta solo se crea si el script ejecuta al menos un chunk que produzca una figura).


## 3. Publicación en GitHub
Para que GitHub muestre los gráficos dentro del .md, es indispensable subir tanto el archivo .md como la carpeta *_files/ generada junto a él:

```powershell
# 1. Verificar archivos nuevos y modificados
git status

# 2. Añadir la carpeta completa del módulo (.Rmd, .md y carpeta de figuras)
git add 02_math_and_stats/multivariate-statistical-analysis-r/01-outlier-detection/

# 3. Confirmar los cambios con un commit descriptivo
git commit -m "feat(stats): add multivariate outlier detection analysis in R"

# 4. Subir al repositorio remoto
git push origin main
```

## 4. Buenas Prácticas y Solución de Problemas
- Evitar archivos .html en repositorios estándar: GitHub no renderiza archivos .html directamente (muestra el código fuente en bruto) y su peso infla el historial de Git debido a las imágenes codificadas en base64. Usa siempre github_document salvo que publiques vía GitHub Pages.
- Caché de figuras obsoletas: Si cambias el nombre de un chunk gráfico en el .Rmd y vuelves a compilar, el .png antiguo puede quedarse huérfano dentro de *_files/figure-gfm/. Elimina la carpeta *_files/ antes de recompilar si haces una reestructuración grande de gráficos.
- Rutas relativas: Nunca uses setwd() dentro del .Rmd. Al compilar, knitr toma automáticamente como directorio de trabajo la carpeta donde reside el archivo .Rmd.