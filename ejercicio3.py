config_base = {
    "host": "localhost",
    "port": 3306,
    "debug": False
}

config_desarrollo = {
    "debug": True,
    "log_level": "verbose"
}

config_produccion = {
    "host": "192.168.1.10",
    "log_level": "error"
}

# Unpacking de diccionarios
config_final_desarrollo = {**config_base, **config_desarrollo}
config_final_produccion = {**config_base, **config_produccion}

print("Desarrollo:", config_final_desarrollo)
print("Producción:", config_final_produccion)




def conectar(host, port, debug, log_level="info"):
    print("Host:", host)
    print("Puerto:", port)
    print("Debug:", debug)
    print("Log:", log_level)

conectar(**config_final_desarrollo)



def conectar(**datos):
    for clave, valor in datos.items():
        print(clave, ":", valor)

conectar(**config_final_produccion)


