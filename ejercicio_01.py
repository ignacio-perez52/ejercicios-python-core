#Ejercicio 1

ventas = [
    {"fecha": "2024-01-01", "producto": "Manzana", "cantidad": 10, "precio": 0.5},
    {"fecha": "2024-01-01", "producto": "Pera", "cantidad": 5, "precio": 0.8},
    {"fecha": "2024-01-02", "producto": "Manzana", "cantidad": 2, "precio": 0.5},
    {"fecha": "2024-01-02", "producto": "Plátano", "cantidad": 8, "precio": 0.3}
]

ingresos_totales = 0


#Ejercicio 2

for v in ventas:
    cantidad= v["cantidad"]
    precio = v["precio"]

    subtotal = cantidad * precio
    ingresos_totales = ingresos_totales+ subtotal

print("ingresos totales: " +str(ingresos_totales))


# Ejercicio 3 

ventas_por_producto = {}

for v in ventas:
    nombre = v["producto"]
    cant = v["cantidad"]
    
    if nombre in ventas_por_producto:

        ventas_por_producto[nombre] = ventas_por_producto[nombre] + cant
    else:

        ventas_por_producto[nombre] = cant

producto_mas_vendido = ""
cantidad_maxima = 0

for p in ventas_por_producto:
    if ventas_por_producto[p] > cantidad_maxima:
        cantidad_maxima = ventas_por_producto[p]
        producto_mas_vendido = p

print("El producto más vendido es: " + producto_mas_vendido)


#Ejercicio 4

precios_por_producto = {}

for v in ventas:
    nombre = v["producto"]
    p_unitario = v["precio"]
    cant = v["cantidad"]
    ingreso_venta = p_unitario * cant
    
    if nombre in precios_por_producto:
        tupla_vieja = precios_por_producto[nombre]
        suma_dinero = tupla_vieja[0] + ingreso_venta
        suma_cantidad = tupla_vieja[1] + cant
        precios_por_producto[nombre] = (suma_dinero, suma_cantidad)
    else:
        precios_por_producto[nombre] = (ingreso_venta, cant)


for p in precios_por_producto:
    datos = precios_por_producto[p]
    promedio = datos[0] / datos[1]
    print("Promedio de " + p + ": " + str(promedio))


#Ejercicio 5

ingresos_por_dia = {}

for v in ventas:
    dia = v["fecha"]
    plata = v["cantidad"] * v["precio"]
    
    if dia in ingresos_por_dia:
        ingresos_por_dia[dia] = ingresos_por_dia[dia] + plata
    else:
        ingresos_por_dia[dia] = plata

print("Ventas por día: " + str(ingresos_por_dia))


#Ejercicio 6 

resumen_ventas = {}

for p in ventas_por_producto:

    cantidad_total_vendida = ventas_por_producto[p]
    
    datos_precio = precios_por_producto[p]
    plata_total = datos_precio[0]
    unidades_totales = datos_precio[1]
    promedio_final = plata_total / unidades_totales
    
    datos_del_producto = {}
    datos_del_producto["cantidad_total"] = cantidad_total_vendida
    datos_del_producto["ingresos_totales"] = plata_total
    datos_del_producto["precio_promedio"] = promedio_final
    
    resumen_ventas[p] = datos_del_producto

print("RESUMEN FINAL")
print(resumen_ventas)