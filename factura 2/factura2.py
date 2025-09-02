#FACTURA EJERCICIO
 
print("*" * 143)
print("*" * 143)
print("*" * 143)
print("*" * 143)
print("TIENDA DE TODO DAVID")
print("NIT. 2716352")
print("============FACTURA No 001====================")

# Factura con varios productos

# Lista de productos con nombre, precio y cantidad
productos = [
    {"nombre": "martillos", "precio": 2600, "cantidad": 2},
    {"nombre": "cemento", "precio": 3200, "cantidad": 1},
    {"nombre": "ladrillos", "precio": 1900, "cantidad": 3},
    {"nombre": "pintura", "precio": 2100, "cantidad": 5}
]

iva_porcentaje = 0.19  # 19% de IVA
subtotal_general = 0
iva_general = 0

print("\n========== FACTURA 001==========")
print(f"{'Producto':<10} {'Cant.':<6} {'P.Unit':<10} {'Subtotal':<10} {'IVA':<10}")

# Calcular cada producto
for p in productos:
    subtotal = p["precio"]*p["cantidad"]
    iva = subtotal * iva_porcentaje
    subtotal_general += subtotal
    iva_general += iva
    
    print(f"{p['nombre']:<10} {p['cantidad']:<6} {p['precio']:<10,.2f} {subtotal:<10,.2f} {iva:<10,.2f}")

total = subtotal_general + iva_general

print("============================================")
print(f"{'Subtotal General:':<20} ${subtotal_general:,.2f}")
print(f"{'IVA Total (19%):':<20} ${iva_general:,.2f}")
print(f"{'TOTAL A PAGAR:':<20} ${total:,.2f}")
print("============================================")
print("*" * 143)
print("*" * 143)
print("*" * 143)
print("*" * 143)