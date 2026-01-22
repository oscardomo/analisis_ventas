import pandas as pd
import matplotlib.pyplot as plt

# ============================================================================
# 1. Cargar datos del CSV
# ============================================================================
df = pd.read_csv('ventas.csv', parse_dates=['fecha'])

# Verificar tipos de datos
print("Tipos de datos:")
print(df.dtypes)
print("\nPrimeras filas:")
print(df.head())


# ============================================================================
# 2. Calcular ventas totales por mes
# ============================================================================
df['mes'] = df['fecha'].dt.to_period('M')

ventas_por_mes = df.groupby('mes').apply(lambda d: (d['cantidad'] * d['precio']).sum())
ventas_por_mes = ventas_por_mes.sort_index()

print("\nVentas totales por mes:")
print(ventas_por_mes.to_frame('Total Ventas'))


# ============================================================================
# 3. Determinar producto más vendido y con mayor ingresos
# ============================================================================
df['ingreso'] = df['cantidad'] * df['precio']

ventas_prod = df.groupby('producto').agg({
    'cantidad': 'sum',
    'ingreso': 'sum'
})

mas_vendido = ventas_prod['cantidad'].idxmax()
mayor_ingreso = ventas_prod['ingreso'].idxmax()

print("\nResumen por producto:")
print(ventas_prod)
print(f"\nProducto más vendido en unidades: {mas_vendido} (total {ventas_prod.loc[mas_vendido, 'cantidad']} unidades)")
print(f"Producto con mayores ingresos: {mayor_ingreso} (total ${ventas_prod.loc[mayor_ingreso, 'ingreso']:.2f})")


# ============================================================================
# 4. Graficar ventas por mes
# ============================================================================
# Convertir índice Period a string para mejor manejo en gráficos
ventas_por_mes_str = ventas_por_mes.copy()
ventas_por_mes_str.index = ventas_por_mes_str.index.astype(str)

plt.figure(figsize=(12, 6))
ventas_por_mes_str.plot(kind='bar', color='steelblue')
plt.title("Ventas Totales por Mes", fontsize=14, fontweight='bold')
plt.xlabel("Mes", fontsize=12)
plt.ylabel("Ventas ($)", fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("ventas_por_mes.png")
print("\nGráfico 'ventas_por_mes.png' guardado.")
plt.show()


# ============================================================================
# 5. Graficar top 5 productos por ingresos
# ============================================================================
top5 = ventas_prod.nlargest(5, 'ingreso')

plt.figure(figsize=(10, 6))
plt.bar(top5.index, top5['ingreso'], color='darkgreen')
plt.title("Top 5 Productos por Ingresos", fontsize=14, fontweight='bold')
plt.ylabel("Ingresos ($)", fontsize=12)
plt.xlabel("Producto", fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top5_productos.png")
print("Gráfico 'top5_productos.png' guardado.")
plt.show()

