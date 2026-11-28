

nota = [8, 9, 7, 10, 6, 5]

acumulator = []
for nota in nota:
    if nota >= 7:
        acumulator.append(("Aprobado", nota))
    else:
        acumulator.append(("Reprobado", nota))
print(acumulator)
