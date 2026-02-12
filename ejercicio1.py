estudiantes = [
    ("Ana", 85, 90, 78, 92),
    ("Luis", 88, 76, 95),
    ("Carlos", 100, 98),
    ("María", 70, 80, 75, 85, 90)
]

resultados = {}

for estudiante in estudiantes:
    nombre, *calificaciones = estudiante   # unpacking
    
    total = 0
    contador = 0
    
    # Tomamos la primera calificación como referencia
    mayor = calificaciones[0]
    menor = calificaciones[0]
    
    for nota in calificaciones:
        total = total + nota
        contador = contador + 1
        
        if nota > mayor:
            mayor = nota
        
        if nota < menor:
            menor = nota
    
    promedio = total / contador
    
    resultados[nombre] = {
        "promedio": promedio,
        "max": mayor,
        "min": menor
    }

# Buscar mejor estudiante
mejor_nombre = ""
mejor_promedio = 0

for nombre, datos in resultados.items():  # unpacking del diccionario
    if datos["promedio"] > mejor_promedio:
        mejor_nombre = nombre
        mejor_promedio = datos["promedio"]

print("Resultados:", resultados)
print("Mejor estudiante:", mejor_nombre)
