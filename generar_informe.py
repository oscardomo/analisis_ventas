import pandas as pd
import base64
from datetime import datetime

# Cargar datos
df = pd.read_csv('ventas.csv', parse_dates=['fecha'])
df['mes'] = df['fecha'].dt.to_period('M')
df['ingreso'] = df['cantidad'] * df['precio']

# Calcular métricas
ventas_por_mes = df.groupby('mes').apply(lambda d: (d['cantidad'] * d['precio']).sum()).sort_index()
ventas_prod = df.groupby('producto').agg({'cantidad': 'sum', 'ingreso': 'sum'})

mas_vendido = ventas_prod['cantidad'].idxmax()
mayor_ingreso = ventas_prod['ingreso'].idxmax()
total_ventas = df['ingreso'].sum()
num_registros = len(df)

# Funciones para embeber imágenes
def embed_image(filepath):
    with open(filepath, 'rb') as img_file:
        img_data = base64.b64encode(img_file.read()).decode()
    return f"data:image/png;base64,{img_data}"

# Embeber imágenes primero
img_ventas = embed_image('ventas_por_mes.png')
img_top5 = embed_image('top5_productos.png')

# Tabla de ventas por mes
ventas_tabla = ventas_por_mes.to_frame('Ingresos').reset_index()
ventas_tabla['mes'] = ventas_tabla['mes'].astype(str)

# Crear filas de tabla de ventas
filas_ventas = ""
for _, row in ventas_tabla.iterrows():
    filas_ventas += f"            <tr><td>{row['mes']}</td><td>${row['Ingresos']:,.2f}</td></tr>\n"

# Crear filas de tabla de productos
filas_productos = ""
for prod in ventas_prod.index:
    cantidad = ventas_prod.loc[prod, 'cantidad']
    ingreso = ventas_prod.loc[prod, 'ingreso']
    precio_promedio = ingreso / cantidad
    filas_productos += f"            <tr><td><strong>{prod}</strong></td><td>{cantidad}</td><td>${ingreso:,.2f}</td><td>${precio_promedio:.2f}</td></tr>\n"

# Generar HTML
html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Informe de Análisis de Ventas</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 1000px;
            margin: 0 auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }}
        .container {{
            background: white;
            border-radius: 10px;
            padding: 40px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }}
        h1 {{
            color: #667eea;
            text-align: center;
            border-bottom: 3px solid #667eea;
            padding-bottom: 15px;
        }}
        h2 {{
            color: #764ba2;
            margin-top: 30px;
            border-left: 5px solid #667eea;
            padding-left: 15px;
        }}
        .metrics {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        .metric-box {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }}
        .metric-value {{
            font-size: 28px;
            font-weight: bold;
            margin: 10px 0;
        }}
        .metric-label {{
            font-size: 14px;
            opacity: 0.9;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background-color: #667eea;
            color: white;
            font-weight: bold;
        }}
        tr:hover {{
            background-color: #f5f5f5;
        }}
        .chart {{
            margin: 30px 0;
            text-align: center;
        }}
        .chart img {{
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }}
        .conclusion {{
            background: #f0f7ff;
            border-left: 5px solid #667eea;
            padding: 20px;
            border-radius: 5px;
            margin-top: 30px;
        }}
        .footer {{
            text-align: center;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            color: #666;
            font-size: 12px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 Informe de Análisis de Ventas 2025</h1>
        
        <h2>📈 Métricas Principales</h2>
        <div class="metrics">
            <div class="metric-box">
                <div class="metric-label">Total de Ventas</div>
                <div class="metric-value">${total_ventas:,.2f}</div>
            </div>
            <div class="metric-box">
                <div class="metric-label">Registros Procesados</div>
                <div class="metric-value">{num_registros}</div>
            </div>
            <div class="metric-box">
                <div class="metric-label">Productos Únicos</div>
                <div class="metric-value">{len(ventas_prod)}</div>
            </div>
            <div class="metric-box">
                <div class="metric-label">Período</div>
                <div class="metric-value">12 meses</div>
            </div>
        </div>

        <h2>🏆 Análisis por Producto</h2>
        <table>
            <tr>
                <th>Producto</th>
                <th>Cantidad Vendida</th>
                <th>Ingresos Totales</th>
                <th>Precio Promedio</th>
            </tr>
{filas_productos}        </table>

        <h2>⭐ Hallazgos Clave</h2>
        <table>
            <tr>
                <th>Criterio</th>
                <th>Producto</th>
                <th>Valor</th>
            </tr>
            <tr>
                <td><strong>Más vendido (unidades)</strong></td>
                <td>{mas_vendido}</td>
                <td>{ventas_prod.loc[mas_vendido, 'cantidad']} unidades</td>
            </tr>
            <tr>
                <td><strong>Mayor ingreso</strong></td>
                <td>{mayor_ingreso}</td>
                <td>${ventas_prod.loc[mayor_ingreso, 'ingreso']:,.2f}</td>
            </tr>
        </table>

        <h2>📅 Ventas por Mes</h2>
        <table>
            <tr>
                <th>Mes</th>
                <th>Ingresos Totales</th>
            </tr>
{filas_ventas}        </table>

        <h2>📊 Gráficos</h2>
        
        <div class="chart">
            <h3>Ventas Totales por Mes</h3>
            <img src="{img_ventas}" alt="Gráfico de ventas por mes">
        </div>
        
        <div class="chart">
            <h3>Top 5 Productos por Ingresos</h3>
            <img src="{img_top5}" alt="Gráfico top 5 productos">
        </div>

        <div class="conclusion">
            <h3>💡 Conclusiones</h3>
            <ul>
                <li><strong>Patrón Temporal:</strong> Las ventas muestran variabilidad a lo largo del año, con un pico notable en septiembre (${ventas_por_mes.max():,.2f}) y un punto bajo en enero (${ventas_por_mes.min():,.2f}).</li>
                <li><strong>Volumen vs. Margen:</strong> El producto {mas_vendido} lidera en cantidad ({ventas_prod.loc[mas_vendido, 'cantidad']} unidades), pero el producto {mayor_ingreso} genera más ingresos (${ventas_prod.loc[mayor_ingreso, 'ingreso']:,.2f}), demostrando la importancia del precio en la estrategia de ventas.</li>
                <li><strong>Recomendación:</strong> Equilibrar estrategia de volumen (producto {mas_vendido}) con estrategia de margen (producto {mayor_ingreso}) para optimizar ingresos totales.</li>
            </ul>
        </div>

        <div class="footer">
            <p>Informe generado automáticamente el {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}</p>
            <p>Análisis de datos sintéticos con fines educativos</p>
        </div>
    </div>
</body>
</html>
"""

# Guardar HTML
with open('informe.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ Informe HTML generado: informe.html")
