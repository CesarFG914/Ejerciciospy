transacciones = [
    ("2024-01-10", "Ana", "deposito", 5000, "MXN"),
    ("2024-01-12", "Luis", "retiro", 1500, "MXN"),
    ("2024-01-15", "Ana", "retiro", 2000, "MXN"),
    ("2024-01-18", "Carlos", "deposito", 7000, "MXN")
]

balances = {}

for fecha, cliente, tipo, monto, moneda in transacciones:  # unpacking
    
    if cliente not in balances:
        balances[cliente] = 0
    
    if tipo == "deposito":
        balances[cliente] = balances[cliente] + monto
    else:
        balances[cliente] = balances[cliente] - monto

# Buscar cliente con mayor balance
cliente_mayor = ""
mayor_balance = 0

for cliente, saldo in balances.items():  # unpacking
    if saldo > mayor_balance:
        cliente_mayor = cliente
        mayor_balance = saldo

print("Balances:", balances)
print("Cliente con mayor balance:", cliente_mayor)
