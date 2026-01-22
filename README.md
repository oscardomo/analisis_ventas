# Análisis de Ventas

Proyecto para análisis, visualización y generación de informes de datos de ventas.

## 📋 Descripción

Este proyecto contiene herramientas para:
- **Analizar datos de ventas** desde un archivo CSV
- **Calcular métricas clave** como ventas por mes, productos más vendidos e ingresos
- **Generar visualizaciones** con gráficos de ventas y análisis de productos
- **Crear informes HTML** profesionales con los resultados del análisis

## 📁 Estructura del Proyecto

```
analisis_ventas/
├── README.md                  # Este archivo
├── ventas.csv                 # Datos de ventas en CSV
├── analisis.py               # Script principal de análisis
├── generar_informe.py        # Script para generar informe HTML
├── analisis_notebook.ipynb   # Notebook interactivo de Jupyter
├── informe.html              # Informe generado en HTML
├── ventas_por_mes.png        # Gráfico de ventas por mes
└── top5_productos.png        # Gráfico de top 5 productos
```

## 🚀 Uso

### 1. Análisis básico
Ejecuta el script de análisis para obtener métricas clave:
```bash
python analisis.py
```

Esto mostrará:
- Tipos de datos del dataset
- Ventas totales por mes
- Resumen por producto
- Producto más vendido
- Producto con mayores ingresos
- Visualizaciones de datos

### 2. Generar informe HTML
Crea un informe profesional con gráficos embebidos:
```bash
python generar_informe.py
```

El informe se guardará en `informe.html` y podrá abrirse en cualquier navegador.

### 3. Análisis interactivo
Para exploración interactiva, abre el notebook:
```bash
jupyter notebook analisis_notebook.ipynb
```

## 📊 Datos de Entrada

El archivo `ventas.csv` debe contener las siguientes columnas:
- `fecha`: Fecha de la venta (formato: YYYY-MM-DD)
- `producto`: Nombre del producto
- `cantidad`: Cantidad vendida
- `precio`: Precio unitario

## 📈 Métricas Calculadas

- **Ventas por mes**: Ingresos totales agrupados mensualmente
- **Producto más vendido**: Producto con mayor cantidad de unidades vendidas
- **Producto con mayores ingresos**: Producto que generó más dinero
- **Resumen por producto**: Cantidad y ingresos para cada producto

## 🛠️ Requisitos

- Python 3.7+
- pandas
- matplotlib
- jupyter (opcional, para el notebook)

Instala las dependencias con:
```bash
pip install pandas matplotlib jupyter
```

## 📝 Archivos Generados

- `informe.html`: Informe completo con análisis y gráficos
- `ventas_por_mes.png`: Gráfico de serie temporal de ventas
- `top5_productos.png`: Gráfico de los 5 productos principales

## 👤 Autor

Proyecto de análisis de datos de ventas
