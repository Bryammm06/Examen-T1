class PuestoTrabajo:
    def __init__(self, codigo=0, descripcion="", areaSolicitante="", plazasRequeridas=0, sueldo=0.0):
        self.codigo = codigo
        self.descripcion = descripcion
        self.areaSolicitante = areaSolicitante
        self.plazasRequeridas = plazasRequeridas
        self.sueldo = sueldo

    def __str__(self):
        return f"Cod: {self.codigo} | {self.descripcion} ({self.areaSolicitante}) | Plazas: {self.plazasRequeridas} | Sueldo: S/{self.sueldo}"

    def __repr__(self):
        return f"[{self.codigo}] {self.descripcion} S/{self.sueldo}"

#FUNCIONES PARA BUSCAR Y ORDENAR

def existePuesto(lst, codigo, descripcion, areaSolicitante) -> bool:
    for p in lst:
        if p.codigo == codigo or p.descripcion == descripcion or p.areaSolicitante == areaSolicitante:
            return True
    return False

def ordBurbujaCodigoDesc(lst):
    n = len(lst)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if lst[j].codigo < lst[j + 1].codigo:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]

def ordInsercionSueldoDesc(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and lst[j].sueldo < key.sueldo:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key

def ordSeleccionInversionDesc(lst):
    n = len(lst)
    for mano in range(n-1):
        posMayor = mano
        for ver in range(mano + 1, n):
            invVer = lst[ver].plazasRequeridas * lst[ver].sueldo
            invMayor = lst[posMayor].plazasRequeridas * lst[posMayor].sueldo
            if invVer > invMayor:
                posMayor = ver
        lst[mano], lst[posMayor] = lst[posMayor], lst[mano]

#MAIN (PRINCIPAL)

#6_PUESTOS_INICIALES_PREDEFINIDOS
lista = [
    PuestoTrabajo(1001, "Programador Backend", "Sistemas", 3, 9500.0),
    PuestoTrabajo(1002, "Analista de Datos", "Marketing", 2, 5500.0),
    PuestoTrabajo(1003, "Diseñador UX", "Desarrollo", 1, 4500.0),
    PuestoTrabajo(1004, "Soporte Tecnico", "IT", 5, 2500.0),
    PuestoTrabajo(1005, "Gerente de Proyectos", "Operaciones", 1, 8000.0),
    PuestoTrabajo(1006, "Especialista Redes", "Infraestructura", 2, 4500.0)
]

while True:
    print("\n--- MENÚ PRINCIPAL ---")
    print("1 - AgregaPuesto")
    print("2 - MostrarTodo")
    print("3 - BorraPuesto")
    print("4 - BuscaSueldo")
    print("5 - PuestosAContratar")
    print("6 - Salir")
    
    opc = int(input("Ingrese una opción: "))
    
    if opc == 1:
        #AGREGAR_PUESTO
        codigo = int(input("Ingrese código: "))
        descripcion = input("Ingrese descripción: ")
        area = input("Ingrese área solicitante: ")
        plazas = int(input("Ingrese plazas requeridas: "))
        sueldo = float(input("Ingrese sueldo: "))
        
        if len(descripcion) >= 3 and len(area) >= 3 and codigo > 0 and plazas > 0 and sueldo > 0:
            if not existePuesto(lista, codigo, descripcion, area):
                nuevo_puesto = PuestoTrabajo(codigo, descripcion, area, plazas, sueldo)
                lista.append(nuevo_puesto)
                print("¡SE AGREGÓ PUESTO CORRECTAMENTE!")
            else:
                print("Error: Ya existe un puesto con el mismo código, descripción o área solicitante.")
        else:
            print("Error de validación: Textos deben tener al menos 3 letras y números ser mayores a cero.")
            
    elif opc == 2:
        #MOSTRAR
        print("\n--- LISTA DE PUESTOS ---")
        for p in lista:
            print(p)
            
    elif opc == 3:
        #BORRAR
        codigoBorrar = int(input("Ingrese el código del puesto a borrar: "))
        ordBurbujaCodigoDesc(lista)
        
        encontrado = False
        for i in range(len(lista) - 1, -1, -1):
            if lista[i].codigo == codigoBorrar:
                print(f"Borrando: {lista[i]}")
                del lista[i]
                encontrado = True
                
        if not encontrado:
            print("No se encontró ningún puesto con ese código.")
            
    elif opc == 4:
        #BUSCAR_SUELDO
        ordInsercionSueldoDesc(lista)
        sueldoBuscar = float(input("Ingrese el sueldo a buscar: "))
        
        izq = 0
        der = len(lista) - 1
        posEncontrada = -1
        
        while izq <= der:
            medio = (izq + der) // 2
            if lista[medio].sueldo == sueldoBuscar:
                posEncontrada = medio
                break
            elif lista[medio].sueldo < sueldoBuscar: 
                # Como está ordenado de más a menos, si el medio es menor, buscamos en la izquierda
                der = medio - 1
            else:
                izq = medio + 1
                
        if posEncontrada != -1:
            inicio = posEncontrada
            fin = posEncontrada
            
            while inicio > 0 and lista[inicio - 1].sueldo == sueldoBuscar:
                inicio -= 1
            while fin < len(lista) - 1 and lista[fin + 1].sueldo == sueldoBuscar:
                fin += 1
                
            print(f"\n--- Puestos encontrados con sueldo S/{sueldoBuscar} ---")
            for i in range(inicio, fin + 1):
                print(lista[i])
        else:
            print("No se encontraron puestos con ese sueldo.")
            
    elif opc == 5:
        #PUESTOS_A_CONTRATAR
        presupuesto = float(input("Ingrese el presupuesto total para contratar: "))
        
        ordSeleccionInversionDesc(lista)
        
        print("\n--- Puestos recomendados a contratar ---")
        gasto_total = 0.0
        
        for p in lista:
            inversion_puesto = p.plazasRequeridas * p.sueldo
            if presupuesto >= inversion_puesto:
                presupuesto -= inversion_puesto
                gasto_total += inversion_puesto
                print(f"Contratar: {p.descripcion} ({p.plazasRequeridas} plazas) - Inversión: S/{inversion_puesto}")
        
        print(f"\nTotal invertido: S/{gasto_total}")
        print(f"Presupuesto sobrante: S/{presupuesto}")
        
    elif opc == 6:
        #SALIR
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Intente de nuevo.")