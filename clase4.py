from datetime import date, timedelta


def pedir_nota(numero):
	while True:
		try:
			nota = float(input(f"Ingresa la nota {numero}: "))
			if 1 <= nota <= 5:
				return nota
			print("La nota debe estar entre 1 y 5.")
		except ValueError:
			print("Entrada invalida. Escribe un numero.")


def opcion_notas():
	print("\n--- Opcion A: Notas de Estudiantes ---")
	estudiantes = {}
	
	# Pedir datos de 3 estudiantes
	for i in range(1, 4):
		print(f"\nEstudiante {i}:")
		nombre_estudiante = input(f"  Nombre: ").strip()
		
		notas = []
		for j in range(1, 4):
			notas.append(pedir_nota(j))
		
		promedio = sum(notas) / len(notas)
		estudiantes[nombre_estudiante] = promedio
	
	# Mostrar resultados
	print(f"\n✓ Resultados:")
	for nombre, promedio in estudiantes.items():
		print(f"  {nombre}: {promedio:.2f}")
	
	# Encontrar el estudiante con mayor promedio
	mejor_estudiante = max(estudiantes, key=estudiantes.get)
	mejor_promedio = estudiantes[mejor_estudiante]
	print(f"\n🏆 Mejor promedio: {mejor_estudiante} con {mejor_promedio:.2f}")


def opcion_meses_vividos():
	print("\n--- Opcion B: Tiempo Vivido ---")
	
	while True:
		fecha_str = input("Ingresa tu fecha de nacimiento (DD/MM/YYYY): ").strip()
		
		try:
			dia, mes, anno = map(int, fecha_str.split("/"))
			fecha_nacimiento = date(anno, mes, dia)
			
			hoy = date.today()
			if fecha_nacimiento > hoy:
				print("❌ La fecha no puede ser en el futuro. Intenta de nuevo.")
				continue
			
			break
		except (ValueError, IndexError):
			print("❌ Formato inválido. Usa DD/MM/YYYY (ej: 15/06/1995). Intenta de nuevo.")
	
	# Calcular meses
	meses_vividos = (hoy.year - fecha_nacimiento.year) * 12 + (hoy.month - fecha_nacimiento.month)
	
	# Calcular días
	dias_vividos = (hoy - fecha_nacimiento).days
	
	# Calcular sábados
	sabados = 0
	fecha_actual = fecha_nacimiento
	while fecha_actual <= hoy:
		if fecha_actual.weekday() == 5:  # 5 = sábado
			sabados += 1
		fecha_actual += timedelta(days=1)

	print(f"\n✓ Resultados:")
	print(f"  Meses vividos: {meses_vividos}")
	print(f"  Dias vividos: {dias_vividos}")
	print(f"  Sabados vividos: {sabados}")
 
 nombre = "Mike"
 print(nombre):
   "imprimir nombre {nombre}"


def main():
	nombre = input("Ingresa tu nombre: ").strip()
	print(f"\nHola, {nombre}!")

	print("Menu de opciones")
	print("A) Notas")
	print("B) Tiempo Vivido")

	opcion = input("Elige una opción: ").strip().upper()

	if opcion == "A":
		opcion_notas()
	elif opcion == "B":
		opcion_meses_vividos()
	else:
		print("Opcion invalida. Debes elegir A o B.")


if __name__ == "__main__":
	main()
