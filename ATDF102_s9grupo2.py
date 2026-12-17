<<<<<<< HEAD
#-----------------------------
#Proyecto: Sistema de gestión inmobiliaria "Myhome SPA"
#-----------------------------

# ------------------------------------------------------------------------------
# 1. Eestructura de datos y variables iniciales
# ------------------------------------------------------------------------------


# --- Grupo: Oficinas ---

#Estructura de oficina = [Id_oficina,Dirección,Gerente,Agente de venta]
variable_oficina = ["Id_oficina:","Dirección:","Gerente:","Agente de venta:"]

#Variables iniciales
oficinas = [[1,"Estación Central","Carlos Pachenco","Fernando López"],
            [2,"El Bosque","Nicolás Andaluz","Roberto Paredes"]]

#Capacidad máxima permitida para este grupo
oficina_max = 10

# --- Grupo: Inmueble ---

#Estructua del inmueble de tipo 1 (Viviendas) = [Id_inmueble,Dirección:[avenida o calle,número,comuna],Tipo: Vivienda,Subtipo: Casa/Departamento,Estado: usada/nueva,Superficie(m^2),Tasa de tasación(UF),Número de habitaciones,Número de baños,Número de cocinas,Características específicas:[]]
#Estructua del inmueble de tipo 2 (Local comercial/Bodega) = [Id_inmueble,Dirección:[avenida o calle,número,comuna],Tipo: Bodega/Local comercial,Superficie(m^2),Tasa de tasación(UF),Número de puertas de acceso,¿Tiene ventanas?: Sí/No,Estructura: acondicionado/planta libre]
variable_inmueble_tipo1 = ["Id_inmueble:","Dirección:","Tipo:","Subtipo:","Estado:","Superficie(m^2):","Tasa de tasación(UF):","Número de habitaciones:","Número de baños:","Número de cocinas:","Características específicas:"] #Las 'características especiales' no tienen un limite en su lista
variable_inmueble_tipo2 = ["Id_inmueble:","Dirección:","Tipo:","Superficie(m^2):","Tasa de tasación(UF):","Número de puertas de acceso:","¿Tiene ventanas?:","Estructura:"]

#Variables iniciales
inmuebles_tipo1 = [[101,["Avenida Vitacura",4380,"Vitacura"],"Vivienda","Departamento","Usada",120,540,4,2,1,[]]]
inmuebles_tipo2 = [[201,["Calle Alonso de Córdova",5870,"Las Condes"],"Bodega",95,1770,2,"Si","acondicionado"]]

#Ambos tipos de inmuebles tienen IDs distintos entre 10X y 20X para diferenciarlos.

#Capacidad máxima permitida para este grupo (siendo la suma del total de filas entre ambos tipos)
inmueble_max = 10

# --- Grupo: Contrato ---
#Estructura del contrato = [Id_contrato,Nombre del propietario,RUT,Número de teléfono (máximo 3): [],Fecha del contrato:[día,mes,año],Plazo del contrato: en meses o indefinido]
variable_contrato = ["Id_contrato:","Nombre del propietario:","RUT:","Número de teléfono:","Fecha del contrato:","Plazo del contrato:"]

#Variables iniciales
contratos = [[1,"Sebastián Ignacio Valdés Rojas","14903221K",[56223456789,56221454508],[15,1,2026],12],
            [2,"Rodrigo Esteban Castillo Navarro","108563415",[56227119034],[23,2,2025],"indefinido"]]

#Capacidad máxima permitida para este grupo
contrato_max = 10

# --- Grupo: Cliente ---
#Estructura del cliente = [Id_cliente,Nombre del cliente,Id_oficina,Id_inmueble,Tipo de contrato: Exclusividad/Sín exclusividad,Monto 0.5% (UF): Solo si tiene exclusividad, sino, queda 'denegado',Tipo de operación: Arriendo/Venta,Fecha de visita a la oficina: [día,mes,año],Comentarios: []]
variable_cliente = ["Id_cliente:","Nombre del cliente:","Id_oficina:","Id_inmueble:","Tipo de contrato:","Monto 0.5% (UF):","Tipo de operación:","Fecha de visita a la oficina:","Comentarios:"] #Los 'comentarios' no tienen un limite en su lista

#Variables iniciales
clientes = [[1,"Benjamín Nicolás Castro Rojas",2,201,"Exclusividad",8.85,"Arriendo",[13,2,2025],[]],
            [2,"Sarah Fernanda Flores Valdez",1,101,"Sin exclusividad","Denegado","Venta",[15,11,2025],["La casa debe ser amarilla"]]]

#Capacidad máxima permitida para este grupo
cliente_max = 10

# --- Fuentes de ingresos (en pesos), 1 de ventas y 1 de arriendos de cada grupo ---
total_ventas_casas = 300000000
total_arriendos_casas = 100000000

total_ventas_depto = 200000000
total_arriendos_depto = 60000000

total_ventas_bodega = 500000000
total_arriendos_bodega = 0

total_ventas_local = 0
total_arriendos_local = 600000000

# Reglas de negocio: 1% gerente, 3% agente de ventas, 3% comisión por operación
comision_gerente = 0.01
comision_agente = 0.03
comision_venta = 0.03

# ------------------------------------------------------------------------------
# 2. FUNCIONES MODULARES (Reutilización, validación y procesamiento)
# ------------------------------------------------------------------------------

def consultar(grupo,datos): # 'grupo' (lista de etiquetas) y 'datos' (matriz de registros).
    for fila in datos:  
        for p in range(len(grupo)):
            print(grupo[p],fila[p])
        print("")

def preguntar_si_no(mensaje): #'mensaje' (texto de la pregunta).
    while True:
        print(mensaje)
        print("0. No")
        print("1. Sí")
        op = int(input("Escoja una opción: "))
        if op == 1:
            return True
        elif op == 0:
            return False
        else:
            print("Opción inválida, solo se acepta 1 o 0, inténtelo de nuevo.")

def elegir_opciones(mensaje, lista): #'mensaje' (encabezado del menú) y 'lista' (opciones disponibles).
    maximo_valor = len(lista)-1 #Maximo_valor es el límite condicional para el segundo ciclo, adaptado al largo de la lista.
    print(mensaje)
    while True:
        n = 0
        while n <= (maximo_valor):
            print(n," ", lista[n]) #'n' es para indexar y numerar cada opción, siendo la que debe escogerse en 'op'.
            n = n + 1
        op = int(input("Escoja una de las opciones: "))
        if 0 <= op <= (maximo_valor):
            return lista[op]
        else:
            print("Opción inválida, solo los números disponibles, inténtelo de nuevo")

def pedir_fecha(contexto):
    dia = int(input("Ingrese el día " + contexto + ": "))
    mes = int(input("Ingrese el mes " + contexto + ": "))
    año = int(input("Ingrese el año " + contexto + ": "))
    return [dia, mes, año]

def pedir_lista_opcional(mensaje_pregunta, mensaje_dato, maximo, es_entero): 
    #'mensaje_pregunta' (pregunta para saber si se desea agregar otro dato).
    #'mensaje_dato' (indica que dato ingresar).
    #'maximo' (número del límite de elementos en la lista o 'None' si no tiene).
    #'es_entero' (indica si los datos son números enteros y exige al menos un ingreso obligatorio: True/False).
    lista = []
    if es_entero:
        dato = int(input(mensaje_dato))
        lista.append(dato)
    while maximo is None or len(lista) < maximo:
        if preguntar_si_no(mensaje_pregunta):
            if es_entero:
                dato = int(input(mensaje_dato))
            else:
                dato = input(mensaje_dato)
            lista.append(dato)
        else:
            break
    return lista

# [Persistencia y confirmación]: Muestra la fila recién creada, la concatena a la matriz de su respectivo grupo y actualiza el contador total de la misma matriz (aplica conteos combinados).

def guardar_y_confirmar(grupo, etiquetas, nueva_fila, nombre_grupo, mensaje_exito="Registro realizado con éxito", cantidad_total=None):
    #'grupo' (matriz). 
    #'etiquetas' (lista con los nombres de las variables de su respectivo grupo). 
    #'nueva_fila' (nuevo registro creado). 
    # 'nombre_grupo' (nombre del grupo). 
    # 'mensaje_exito' (opcional, por defecto "Registro realizado con éxito") (texto de confirmación del guardado). 
    # 'cantidad_total' (opcional, por defecto None) (el conteo actualizable de registros de un grupo).
    consultar(etiquetas, nueva_fila)
    grupo = grupo + nueva_fila
    print(mensaje_exito + ": ")
    print("")
    if cantidad_total is None:
        cantidad_total = len(grupo)
    else:
        cantidad_total = cantidad_total + len(nueva_fila)
    print("Número actualizado de " + nombre_grupo + ":", cantidad_total)
    return grupo

# [Motor de búsqueda simple]: Filtra una matriz por 1 criterio [índice_columna, valor]

def filtrar_filas(grupo,posicion_variable_interes):
    #'grupo' (matriz)
    #posicion_variable_interes ()
    resultados = []
    for fila in grupo:
        if fila[posicion_variable_interes[0]] == posicion_variable_interes[1]:
            resultados.append(fila)

    if resultados == []:
        print("No se encuentran filas con esta especificación.")
    return resultados

# [Motor de búsqueda multivariable]: Filtra una matriz exigiendo que cada fila cumpla todos los criterios de las variables seleccionadas.

def filtrar_filas_mv(grupo, posicion_variable_interes):
    resultados = []
    for fila in grupo:
        cumple_todas_variables = True
        for f in posicion_variable_interes:
            if fila[f[0]] != f[1]:
                cumple_todas_variables = False

        if cumple_todas_variables:
            resultados.append(fila)

    if resultados == []:
        print("No se encuentran filas con esta especificación.")
    return resultados

# [Control de capacidad]: Impide sobrepasar el límite máximo de cada grupo
def acceso_ingresar(total_grupox,max_grupo,grupo):
    if total_grupox < max_grupo:
        return True
    else:
        print("No se puede agregar más porque se alcanzó la máxima capacidad de",max_grupo,grupo +".")   
        return False

# [Captura estructurada]: Retorna una dirección como [calle, número, comuna]
def ingresar_direccion(contexto):
    avenida_calle = input( "Ingrese la avenida o calle del "+ contexto + ": ")
    numero = int(input("Ingrese el número del " + contexto + ": "))
    comuna = input("Ingrese la comuna del " + contexto + ": ")
    return [avenida_calle, numero, comuna]

# [Generador de clave primaria simple]: Asigna un ID correlativo (1, 2, 3...)
def ingresar_id(grupo):
    return len(grupo) + 1

# [Integridad referencial]: Lista los IDs existentes de oficinas o inmuebles y obliga al usuario a elegir uno válido antes de vincularlo al grupo cliente.

def elegir_id(mensaje, grupo):
    while True:
        print(mensaje)
        for i in grupo:
            print(i[0])
        id_seleccionado = int(input())

        for i in grupo:
            if id_seleccionado == i[0]:
                return id_seleccionado
        print("Opción inválida, solo los números disponibles, inténtelo de nuevo")

# [Generador de clave primaria diferenciada]: Incrementa el último ID de la matriz
# manteniendo la serie 10X para viviendas y 20X para bodegas/locales comerciales.

#Asigna un ID diferencial entre vivienda (10X) y bodega/local comercial (20X) para el nuevo inmueble
def v_bl(tipo_inmueble):
    id_todos = []
    for id_existente in tipo_inmueble:
        id_todos.append(id_existente[0])
    return id_todos[-1] + 1

# [Cálculo y estado financiero]: Suma los montos de la fuente elegida y retorna una lista para el reporte financiero [total_pesos, nombre_fuente, bandera_activo] de las comisiones.

def para_ing(parametros,mensaje):
    print("Ingresos totales de",mensaje + ":",sum(parametros))
    return [sum(parametros),mensaje,True]

# [Submenú dinámico de reportes]: Despliega un reporte financiero de las categorías de ventas o arriendos.

def reporte_v_o(grupo_venta_o_arriendo):
    print("Seleccione el reporte a visualizar:")
    maxima_posicion = len(grupo_venta_o_arriendo)-1
    while True:
        n = 0
        while n <= (maxima_posicion):
            print(n," ", grupo_venta_o_arriendo[n][0])
            n = n + 1
        op = int(input("Escoja una de las opciones: "))
        if 0 <= op <= (maxima_posicion):
            return para_ing([grupo_venta_o_arriendo[op][1]],grupo_venta_o_arriendo[op][0])
        else:
            print("Opción inválida, solo los números disponibles, inténtelo de nuevo")

# ------------------------------------------------------------------------------
# 3. CICLO PRINCIPAL DE NAVEGACIÓN (Interfaz de usuario por consola)
# ------------------------------------------------------------------------------
while True:
    print("====================================================")
    print("Bienvenidos al menú de la mejor inmobiliaria de Chile")
    print("=====================================================")

    opcion_principal = elegir_opciones("A continuación se mostrarán las alternativas de navegación:",["Solicitar datos","Registrar nuevos datos","Solicitar reporte de venta o arriendo","Salir del sistema"])

    # ==========================================================================
    # MÓDULO 1: CONSULTA DE DATOS (3 niveles de granularidad)
    # ==========================================================================
    if opcion_principal == "Solicitar datos":

        while True:
            print("......................................................")
            print("Menú de consulta de datos:")
            print("......................................................")

            #Paso 1: Definir el alcance de la búsqueda (Todo, un conjunto específico o 1 Fila)
            tipo_consulta = elegir_opciones("Escoja la opción del tipo de consulta sobre el grupo escogido:",["Ver todos los datos del grupo","Ver un conjunto de filas específico de un grupo","Ver 1 fila específica","Volver al menú principal"])

            if tipo_consulta == "Volver al menú principal":
                print("Volviendo al menú principal.")
                break

            #Paso 2: Seleccionar el grupo (Oficinas, Inmuebles, Contratos o Clientes)
            num_consulta = elegir_opciones("Escoja la opción para elegir uno de los grupos a consultar:",["Consultar oficinas registradas","Consultar inmuebles registrados","Consultar contratos de propietarios registrados","Consultar las visitas de clientes registrados","Volver a la selección de consultas"])

            if num_consulta == "Volver a la selección de consultas":
                continue

            #--- 1°Opción: Ver todas las filas de un grupo específico de datos ---
            if tipo_consulta == "Ver todos los datos del grupo":
                if num_consulta == "Consultar oficinas registradas":
                    print("Oficinas registradas:")
                    consultar(variable_oficina,oficinas)
                elif num_consulta == "Consultar inmuebles registrados":
                    print("Inmuebles registrados:")
                    consultar(variable_inmueble_tipo1,inmuebles_tipo1)
                    consultar(variable_inmueble_tipo2,inmuebles_tipo2)
                elif num_consulta == "Consultar contratos de propietarios registrados":
                    print("Contratos registrados:")
                    consultar(variable_contrato,contratos)
                elif num_consulta == "Consultar las visitas de clientes registrados":
                    print("Clientes registrados:")
                    consultar(variable_cliente,clientes)

            #--- 2°Opción: Ver un conjunto de filas específicas de un cierto grupo ---
            elif tipo_consulta == "Ver un conjunto de filas específico de un grupo":

                # Oficinas
                if num_consulta == "Consultar oficinas registradas":
                    direccion = input("Especifique la variable 'Dirección': ")
                    con_var = [1,direccion]
                    d_e = filtrar_filas(oficinas,con_var)
                    consultar(variable_oficina,d_e)

                # Inmuebles
                elif num_consulta == "Consultar inmuebles registrados":

                    tipo = elegir_opciones("Especifique la variable 'tipo':",["Vivienda","Bodega/Local comercial"])
                    if tipo == "Vivienda":
                        if preguntar_si_no("¿Quiere especificar también el subtipo de vivienda?"):
                            subtipo = elegir_opciones("Especifique el subtipo de vivienda:",["Casa","Departamento"])
                            con_var = [3,subtipo]
                            d_e = filtrar_filas(inmuebles_tipo1,con_var)
                            consultar(variable_inmueble_tipo1,d_e)
                        else:
                            consultar(variable_inmueble_tipo1, inmuebles_tipo1)

                    else:
                        if preguntar_si_no("¿Quiere especificar también si el inmueble es una bodega o un local comercial?"):
                            subtipo = elegir_opciones("Especifique el tipo de inmueble comercial:",["Bodega","Local comercial"])
                            con_var = [2,subtipo]
                            d_e = filtrar_filas(inmuebles_tipo2,con_var)
                            consultar(variable_inmueble_tipo2,d_e)
                        else:
                            consultar(variable_inmueble_tipo2, inmuebles_tipo2)

                # Contratos
                elif num_consulta == "Consultar contratos de propietarios registrados":
                    while True:
                        filtros = []
                        print("Seleccione al menos 1 variable para filtrar los contratos:")

                        if preguntar_si_no("¿Desea filtrar por 'Nombre del propietario'?"):
                            nombre = input("Especifique el 'Nombre del propietario': ")
                            filtros.append([1, nombre])

                        if preguntar_si_no("¿Desea filtrar por 'Fecha del contrato'?"):
                            fecha = pedir_fecha("de la firma del contrato")
                            filtros.append([4, fecha])

                        if filtros != []:
                            break
                        else:
                            print("Debe seleccionar al menos 1 variable. Inténtelo nuevamente.")

                    d_e = filtrar_filas_mv(contratos,filtros)
                    consultar(variable_contrato,d_e)

                # Clientes
                elif num_consulta == "Consultar las visitas de clientes registrados":
                    while True:
                        filtros = []
                        print("Seleccione al menos 1 variable para filtrar las visitas de clientes:")

                        if preguntar_si_no("¿Desea filtrar por 'Nombre del cliente'?"):
                            nombre = input("Ingrese el nombre del cliente: ")
                            filtros.append([1, nombre])
                        
                        if preguntar_si_no("¿Desea filtrar por 'Id_oficina'?"):
                            id_ofi = int(input("Ingrese el ID de la oficina: "))
                            filtros.append([2, id_ofi])

                        if preguntar_si_no("¿Desea filtrar por 'Id_inmueble'?"):
                            id_inm = int(input("Ingrese el ID del inmueble: "))
                            filtros.append([3, id_inm])

                        if preguntar_si_no("¿Desea filtrar por 'Tipo de contrato'?"):
                            contrato = elegir_opciones("Especifique el tipo de contrato:",["Exclusividad","Sin exclusividad"])
                            filtros.append([4, contrato])

                        if preguntar_si_no("¿Desea filtrar por 'Tipo de operación'?"):
                            operacion = elegir_opciones("Especifique el tipo de operación:",["Venta","Arriendo"])
                            filtros.append([6, operacion])

                        if preguntar_si_no("¿Desea filtrar por 'Fecha de visita'?"):
                            fecha = pedir_fecha("en que se realiza la visita del cliente")
                            filtros.append([7, fecha])

                        if filtros != []:
                            break
                        else:
                            print("Debe seleccionar al menos 1 variable. Inténtelo nuevamente.")

                    d_e = filtrar_filas_mv(clientes,filtros)
                    consultar(variable_cliente,d_e)

            #--- 3°Opción: Ver 1 fila específica de un cierto grupo ---
            elif tipo_consulta == "Ver 1 fila específica":
                #Oficina
                if num_consulta == "Consultar oficinas registradas":
                    vx = elegir_opciones("Especifique qué variable utilizar:",["Id_oficina","Gerente","Agente de venta"])
                    if vx == "Id_oficina":
                        i_Id_oficina = int(input("Ingrese un ID de la oficina: "))
                        con_var = [0,i_Id_oficina]
                    elif vx == "Gerente":
                        i_gerente = input("Ingrese un nombre de gerente: ")
                        con_var = [2,i_gerente]
                    else:
                        i_agente = input("Ingrese un nombre de agente de venta: ")
                        con_var = [3,i_agente]
                    d_e = filtrar_filas(oficinas,con_var)
                    consultar(variable_oficina,d_e)

                #Inmueble
                elif num_consulta == "Consultar inmuebles registrados":
                    tipo = elegir_opciones("Especifique la variable 'tipo':",["Vivienda","Bodega/Local comercial"])
                    vx = elegir_opciones("Especifique qué variable utilizar:",["Id_inmueble","Dirección"])

                    if vx == "Id_inmueble":

                        i_Id_inmueble = int(input("Ingrese un ID de inmueble: "))
                        con_var = [0,i_Id_inmueble]

                    else:

                        i_direccion = ingresar_direccion("del inmueble")
                        con_var = [1,i_direccion]

                    if tipo == "Vivienda":

                        d_e = filtrar_filas(inmuebles_tipo1,con_var)
                        consultar(variable_inmueble_tipo1,d_e)

                    else:

                        d_e = filtrar_filas(inmuebles_tipo2,con_var)
                        consultar(variable_inmueble_tipo2,d_e)

                #Contrato
                elif num_consulta == "Consultar contratos de propietarios registrados":

                    vx = elegir_opciones("Especifique qué variable utilizar:",["Id_contrato","RUT"])

                    if vx == "Id_contrato":

                        i_Id_contrato = int(input("Ingrese un ID del contrato: "))
                        con_var = [0,i_Id_contrato]  

                    else:

                        i_rut = input("Ingrese un RUT: ")
                        con_var = [2,i_rut]

                    d_e = filtrar_filas(contratos,con_var)
                    consultar(variable_contrato,d_e)  

                #Cliente
                elif num_consulta == "Consultar las visitas de clientes registrados":
                    i_Id_cliente = int(input("Ingrese un ID del cliente: "))
                    con_var = [0,i_Id_cliente]                        

                    d_e = filtrar_filas(clientes,con_var)
                    consultar(variable_cliente,d_e)  

    # ==========================================================================
    # MÓDULO 2: REGISTRO DE NUEVOS DATOS (Validación de tope y reglas de negocio)
    # ==========================================================================
    elif opcion_principal == "Registrar nuevos datos":
        while True:
            print("......................................................")
            print("Menú para registrar datos nuevos:")
            print("......................................................")

            llave_secundaria_registrar = elegir_opciones("Escoja una de las siguientes opciones:",["Nueva oficina","Nuevo inmueble","Nuevo contrato","Nueva visita","Volver al menú principal"])
            
            #--- 1°Opción: Nueva oficina ---
            if llave_secundaria_registrar == "Nueva oficina":

                if acceso_ingresar(len(oficinas),oficina_max,"oficinas"):

                    print("Registro de información de la oficina")
                    print("")

                    oficina = input("Introduzca la dirección de la sucursal de la oficina: ")
                    gerente_oficina = input("Introduzca el nombre del gerente de oficina: ")
                    agente_venta = input("Introduzca el nombre del agente de venta: ")

                    nueva_oficina = [[ingresar_id(oficinas),oficina,gerente_oficina,agente_venta]]

                    oficinas = guardar_y_confirmar(oficinas,variable_oficina,nueva_oficina,"oficinas","Oficina registrada con éxito")

            #--- 2°Opción: Nuevo inmueble ---
            elif llave_secundaria_registrar == "Nuevo inmueble":
                # Valida que la suma combinada de ambas matrices no supere inmueble_max (10)
                if acceso_ingresar(len(inmuebles_tipo1 + inmuebles_tipo2), inmueble_max, "inmuebles"):

                    print("Registro de la información general del inmueble")
                    print("")

                    direccion = ingresar_direccion("del inmueble")
                    superficie_m2 = int(input("Introduzca la superficie del inmueble (m^2): "))
                    valor_tasacion = float(input("Introduzca el valor de tasación del inmueble (UF): "))

                    print("")
                    print("Registro de la información específica del inmueble")
                    print("")

                    tipo_inmueble = elegir_opciones("Indique la opción del tipo de inmueble a registrar: ", ["Vivienda","Bodega/Local comercial"])

                    if tipo_inmueble == "Vivienda":

                        tipo = "Vivienda"

                        id_inmueble = v_bl(inmuebles_tipo1) # Asigna ID 102, 103...

                        subtipo_determinado = elegir_opciones("Indique el subtipo de la vivienda:", ["Casa","Departamento"])

                        estado_determinado = elegir_opciones("Especifica el estado de la vivienda:", ["Nueva","Usada"])                   
                            
                        n_habitaciones = int(input("Indique el número de habitaciones: "))
                        n_baños = int(input("Indique el número de baños: "))
                        n_cocinas = int(input("Indique el número de cocinas: "))

                        caract_fica = pedir_lista_opcional("¿Quiere agregar una característica específica del inmueble?","Ingrese la característica: ",None,False)

                        nueva_inmueble = [[id_inmueble,direccion,tipo,subtipo_determinado,estado_determinado,superficie_m2,valor_tasacion,n_habitaciones,n_baños,n_cocinas,caract_fica]]

                        inmuebles_tipo1 = guardar_y_confirmar(inmuebles_tipo1,variable_inmueble_tipo1,nueva_inmueble,"inmuebles","Inmueble registrado con éxito",len(inmuebles_tipo1 + inmuebles_tipo2))

                    else:
                        subgrupo_determinado = elegir_opciones("Indique si el inmueble es una bodega o local comercial:", ["Bodega","Local comercial"])
                        
                        id_inmueble = v_bl(inmuebles_tipo2) # Asigna ID 102, 103...

                        numero_puertas =  int(input("Indique el número de puertas de acceso: "))
                        ven_confirmada = elegir_opciones("Indique la presencia de ventanas (No/Sí): ", ["No","Sí"])
                        estructura_determinado = elegir_opciones("Especifica la estructura del inmueble:", ["Acondicionado","Planta libre"])

                        nueva_inmueble = [[id_inmueble,direccion,subgrupo_determinado,superficie_m2,valor_tasacion,numero_puertas,ven_confirmada,estructura_determinado]]

                        inmuebles_tipo2 = guardar_y_confirmar(inmuebles_tipo2,variable_inmueble_tipo2,nueva_inmueble,"inmuebles","Inmueble registrado con éxito",len(inmuebles_tipo1 + inmuebles_tipo2))

            #--- 3°Opción: Nuevo contrato ---
            elif llave_secundaria_registrar == "Nuevo contrato":

                if acceso_ingresar(len(contratos), contrato_max, "contratos"):

                    #Información del propietario que ofrecerá el inmueble
                    print("Registro de información del propietario y de su contrato en el que ingresó su inmueble")
                    print("")

                    nombre_propietario = input("Introduzca el nombre completo del propietario: ")
                    rut_propietario = input("Introduzca el RUT: ")

                    # Exige 1 teléfono obligatorio y permite hasta un máximo de 3
                    telefono = pedir_lista_opcional("¿Quiere introducir otro número de teléfono (máximo 3)?","Introduzca un número de teléfono del propietario: ",3,True)

                    fecha_contrato = pedir_fecha("en que fue firmado el contrato")

                    if preguntar_si_no("Indique si el plazo en que el contrato debe cumplirse está definido o no"):
                        plazo_contrato = int(input("Indique el plazo en 'meses': "))

                    else:
                        plazo_contrato = "Indefinido"

                    nuevo_contrato = [[ingresar_id(contratos),nombre_propietario,rut_propietario,telefono,fecha_contrato,plazo_contrato]]

                    contratos = guardar_y_confirmar(contratos,variable_contrato,nuevo_contrato,"contratos","Contrato registrado con éxito")

            #--- 4°Opción: Nueva cliente de visita ---
            elif llave_secundaria_registrar == "Nueva visita":
                if acceso_ingresar(len(clientes), cliente_max, "visitas"):

                    print("Registro de información de visita")
                    print("")

                    nombre_cliente = input("Ingrese nombre completo del cliente: ")

                    # Valida integridad referencial contra los IDs disponibles en oficinas e inmuebles
                    oficina_visitar = int(elegir_id("Ingrese el ID disponible de la oficina que el cliente visitó:",oficinas))

                    inmueble_elegir = elegir_opciones("Especifique el tipo de inmueble que al cliente le interesa:",["Vivienda","Bodega/Local comercial"])

                    if inmueble_elegir == "Vivienda":
                    
                        inmueble_interes = elegir_id("Ingrese el ID disponible del inmueble que el cliente quiere comprar o arrendar:",inmuebles_tipo1)

                    else:
                    
                        inmueble_interes = elegir_id("Ingrese el ID disponible del inmueble que el cliente quiere comprar o arrendar:",inmuebles_tipo2)

                    tipo_contrato = elegir_opciones("Especifique el tipo de contrato comercial a realizar:",["Exclusividad","Sin exclusividad"])

                    # Regla de negocio: Si hay exclusividad, cobra el 0.5% de la tasación (UF);
                    # de lo contrario, el monto queda marcado como 'Denegado'.
                    if tipo_contrato == "Exclusividad":
                        if inmueble_elegir == "Vivienda":
                        
                            for i in inmuebles_tipo1:
                                if i[0] == inmueble_interes:
                                    monto = i[6] * 0.5 / 100

                        else:
                            for i in inmuebles_tipo2:
                                if i[0] == inmueble_interes:
                                    monto = i[4] * 0.5 / 100
                        
                    else:
                        monto = "Denegado"

                    tipo_operacion = elegir_opciones("Especifique el tipo de operación: ",["Venta","Arriendo"])

                    fecha = pedir_fecha("de la visita del cliente")

                    comentario = pedir_lista_opcional("¿Quiere agregar algún comentario del cliente?","Ingrese el comentario: ",None,False)

                    nuevo_cliente= [[ingresar_id(clientes),nombre_cliente,oficina_visitar,inmueble_interes,tipo_contrato,monto,tipo_operacion,fecha,comentario]]

                    clientes = guardar_y_confirmar(clientes,variable_cliente,nuevo_cliente,"clientes","Cliente registrado con éxito")

            elif llave_secundaria_registrar == "Volver al menú principal":
                print("Volviendo al menú principal")
                break

    # ==========================================================================
    # MÓDULO 3: REPORTABILIDAD FINANCIERA Y CÁLCULO DE COMISIONES
    # ==========================================================================
    elif opcion_principal == "Solicitar reporte de venta o arriendo":

        # Estado inicial: [monto_base, nombre_fuente, hay_reporte_previo (True/False)].
        parametros_ingresos = [0, "", False]

        while True:

            print("Solicitud de reportabilidad")
            print("")
            
            opcion_reporte = elegir_opciones("Seleccione el reporte que desea visualizar:",["Volver al menú principal","Total de ingresos","Total de ingresos por ventas","Total de ingresos por arriendo","Ingresos de la oficina"])

            if opcion_reporte == "Volver al menú principal":
                print("Volviendo al menú principal")
                break

            # Suma global de todas las fuentes de ingresos.
            elif opcion_reporte == "Total de ingresos":

                parametros_ingresos = para_ing([total_ventas_casas,total_ventas_depto,total_arriendos_casas,total_arriendos_depto,total_ventas_bodega,total_arriendos_bodega,total_ventas_local,total_arriendos_local],"todos los inmuebles")
            
            # Desglose de ventas mediante las opciones del reporte [Fuente de ingresos, monto].
            elif opcion_reporte == "Total de ingresos por ventas":

                ventas = [["Total de ventas globales",(total_ventas_casas+total_ventas_depto+total_ventas_bodega+total_ventas_local)],["Total de ventas en casas",total_ventas_casas],["Total de ventas en departamentos",total_ventas_depto],["Total de ventas en bodegas",total_ventas_bodega],["Total de ventas en locales comerciales",total_ventas_local]]

                parametros_ingresos = reporte_v_o(ventas)

            # Desglose de arriendos mediante las opciones del reporte [Fuente de ingresos, monto].
            elif opcion_reporte == "Total de ingresos por arriendo":

                arriendos = [["Total de arriendos globales",(total_arriendos_casas+total_arriendos_depto+total_arriendos_bodega+total_arriendos_local)],["Total de arriendos en casas",total_arriendos_casas],["Total de arriendos en departamentos",total_arriendos_depto],["Total de arriendos en bodegas",total_arriendos_bodega],["Total de arriendos en locales comerciales",total_arriendos_local]]

                parametros_ingresos = reporte_v_o(arriendos)

            # Calcula las comisiones sobre la última fuente consultada.
            elif opcion_reporte == "Ingresos de la oficina":
                if parametros_ingresos[2]:
                    ingreso_gerente = comision_gerente * parametros_ingresos[0]
                    ingreso_agente = comision_agente * parametros_ingresos[0]
                    ingreso_comision = comision_venta * parametros_ingresos[0]

                    print("Ingresos de la oficina, de una fuente específica:")
                    print("")
                    print("Fuente:",parametros_ingresos[1])
                    print("Ingresos totales: ", parametros_ingresos[0])
                    print("Ingresos por comisión de gerente: ", ingreso_gerente)
                    print("Ingreso por comisión de agente: ", ingreso_agente)
                    print("Ingreso por comisión: ", ingreso_comision)
                    
                else:
                    print("No se ha especificado un ingreso ni su fuente.")

    # ==========================================================================
    # SALIDA DEL SISTEMA
    # ==========================================================================
    elif opcion_principal == "Salir del sistema":
        print("Adiós")
=======
#-----------------------------
#Proyecto: Sistema de gestión inmobiliaria "Myhome SPA"
#-----------------------------

# ------------------------------------------------------------------------------
# 1. Eestructura de datos y variables iniciales
# ------------------------------------------------------------------------------


# --- Grupo: Oficinas ---

#Estructura de oficina = [Id_oficina,Dirección,Gerente,Agente de venta]
variable_oficina = ["Id_oficina:","Dirección:","Gerente:","Agente de venta:"]

#Variables iniciales
oficinas = [[1,"Estación Central","Carlos Pachenco","Fernando López"],
            [2,"El Bosque","Nicolás Andaluz","Roberto Paredes"]]

#Capacidad máxima permitida para este grupo
oficina_max = 10

# --- Grupo: Inmueble ---

#Estructua del inmueble de tipo 1 (Viviendas) = [Id_inmueble,Dirección:[avenida o calle,número,comuna],Tipo: Vivienda,Subtipo: Casa/Departamento,Estado: usada/nueva,Superficie(m^2),Tasa de tasación(UF),Número de habitaciones,Número de baños,Número de cocinas,Características específicas:[]]
#Estructua del inmueble de tipo 2 (Local comercial/Bodega) = [Id_inmueble,Dirección:[avenida o calle,número,comuna],Tipo: Bodega/Local comercial,Superficie(m^2),Tasa de tasación(UF),Número de puertas de acceso,¿Tiene ventanas?: Sí/No,Estructura: acondicionado/planta libre]
variable_inmueble_tipo1 = ["Id_inmueble:","Dirección:","Tipo:","Subtipo:","Estado:","Superficie(m^2):","Tasa de tasación(UF):","Número de habitaciones:","Número de baños:","Número de cocinas:","Características específicas:"] #Las 'características especiales' no tienen un limite en su lista
variable_inmueble_tipo2 = ["Id_inmueble:","Dirección:","Tipo:","Superficie(m^2):","Tasa de tasación(UF):","Número de puertas de acceso:","¿Tiene ventanas?:","Estructura:"]

#Variables iniciales
inmuebles_tipo1 = [[101,["Avenida Vitacura",4380,"Vitacura"],"Vivienda","Departamento","Usada",120,540,4,2,1,[]]]
inmuebles_tipo2 = [[201,["Calle Alonso de Córdova",5870,"Las Condes"],"Bodega",95,1770,2,"Si","acondicionado"]]

#Ambos tipos de inmuebles tienen IDs distintos entre 10X y 20X para diferenciarlos.

#Capacidad máxima permitida para este grupo (siendo la suma del total de filas entre ambos tipos)
inmueble_max = 10

# --- Grupo: Contrato ---
#Estructura del contrato = [Id_contrato,Nombre del propietario,RUT,Número de teléfono (máximo 3): [],Fecha del contrato:[día,mes,año],Plazo del contrato: en meses o indefinido]
variable_contrato = ["Id_contrato:","Nombre del propietario:","RUT:","Número de teléfono:","Fecha del contrato:","Plazo del contrato:"]

#Variables iniciales
contratos = [[1,"Sebastián Ignacio Valdés Rojas","14903221K",[56223456789,56221454508],[15,1,2026],12],
            [2,"Rodrigo Esteban Castillo Navarro","108563415",[56227119034],[23,2,2025],"indefinido"]]

#Capacidad máxima permitida para este grupo
contrato_max = 10

# --- Grupo: Cliente ---
#Estructura del cliente = [Id_cliente,Nombre del cliente,Id_oficina,Id_inmueble,Tipo de contrato: Exclusividad/Sín exclusividad,Monto 0.5% (UF): Solo si tiene exclusividad, sino, queda 'denegado',Tipo de operación: Arriendo/Venta,Fecha de visita a la oficina: [día,mes,año],Comentarios: []]
variable_cliente = ["Id_cliente:","Nombre del cliente:","Id_oficina:","Id_inmueble:","Tipo de contrato:","Monto 0.5% (UF):","Tipo de operación:","Fecha de visita a la oficina:","Comentarios:"] #Los 'comentarios' no tienen un limite en su lista

#Variables iniciales
clientes = [[1,"Benjamín Nicolás Castro Rojas",2,201,"Exclusividad",8.85,"Arriendo",[13,2,2025],[]],
            [2,"Sarah Fernanda Flores Valdez",1,101,"Sin exclusividad","Denegado","Venta",[15,11,2025],["La casa debe ser amarilla"]]]

#Capacidad máxima permitida para este grupo
cliente_max = 10

# --- Fuentes de ingresos (en pesos), 1 de ventas y 1 de arriendos de cada grupo ---
total_ventas_casas = 300000000
total_arriendos_casas = 100000000

total_ventas_depto = 200000000
total_arriendos_depto = 60000000

total_ventas_bodega = 500000000
total_arriendos_bodega = 0

total_ventas_local = 0
total_arriendos_local = 600000000

# Reglas de negocio: 1% gerente, 3% agente de ventas, 3% comisión por operación
comision_gerente = 0.01
comision_agente = 0.03
comision_venta = 0.03

# ------------------------------------------------------------------------------
# 2. FUNCIONES MODULARES (Reutilización, validación y procesamiento)
# ------------------------------------------------------------------------------

# [Salida estándar]: Visualizar cada dato con su etiqueta correspondiente
def consultar(grupo,datos):
    for fila in datos:
        for p in range(len(grupo)):
            print(grupo[p],fila[p])
        print("")

# [Validación binaria]: Escoge entre Sí o No retornando un booleano (True/False)
def preguntar_si_no(mensaje):
    while True:
        print(mensaje)
        print("0. No")
        print("1. Sí")
        op = int(input("Escoja una opción: "))
        if op == 1:
            return True
        elif op == 0:
            return False
        else:
            print("Opción inválida, solo se acepta 1 o 0, inténtelo de nuevo.")

# [Motor de menús dinámicos]: Muestra las opciones a partir de cualquier lista numerada y retorna la opción elegida.
def elegir_opciones(mensaje, lista):
    maximo_valor = len(lista)-1
    print(mensaje)
    while True:
        n = 0
        while n <= (maximo_valor):
            print(n," ", lista[n])
            n = n + 1
        op = int(input("Escoja una de las opciones: "))
        if 0 <= op <= (maximo_valor):
            return lista[op]
        else:
            print("Opción inválida, solo los números disponibles, inténtelo de nuevo")

# [Captura estructurada]: Retorna una fecha como [día, mes, año]
def pedir_fecha(contexto):
    dia = int(input("Ingrese el día " + contexto + ": "))
    mes = int(input("Ingrese el mes " + contexto + ": "))
    año = int(input("Ingrese el año " + contexto + ": "))
    return [dia, mes, año]

# [Captura polimórfica de sublistas]:Retorna una lista de datos que unifica 3 casos de uso:
# 1) Numeros de teléfono (es_entero=True, maximo=3)
# 2) Características específicas de la vivienda (es_entero=False, maximo=None)
# 3) Comentarios del cliente (es_entero=False, maximo=None)

def pedir_lista_opcional(mensaje_pregunta, mensaje_dato, maximo, es_entero):
    lista = []
    if es_entero:
        dato = int(input(mensaje_dato))
        lista.append(dato)
    while maximo is None or len(lista) < maximo: 
        if preguntar_si_no(mensaje_pregunta):
            if es_entero:
                dato = int(input(mensaje_dato))
            else:
                dato = input(mensaje_dato)
            lista.append(dato)
        else:
            break
    return lista

# [Persistencia y confirmación]: Muestra la fila recién creada, la concatena a la matriz de su respectivo grupo y actualiza el contador total de la misma matriz (aplica conteos combinados).

def guardar_y_confirmar(grupo, etiquetas, nueva_fila, nombre_grupo, mensaje_exito="Registro realizado con éxito", cantidad_total=None):
    consultar(etiquetas, nueva_fila)
    grupo = grupo + nueva_fila
    print(mensaje_exito + ": ")
    print("")
    if cantidad_total is None:
        cantidad_total = len(grupo)
    else:
        cantidad_total = cantidad_total + len(nueva_fila)
    print("Número actualizado de " + nombre_grupo + ":", cantidad_total)
    return grupo

# [Motor de búsqueda simple]: Filtra una matriz por 1 criterio [índice_columna, valor]

def filtrar_filas(grupo,posicion_variable_interes):
    resultados = []
    for fila in grupo:
        if fila[posicion_variable_interes[0]] == posicion_variable_interes[1]:
            resultados.append(fila)

    if resultados == []:
        print("No se encuentran filas con esta especificación.")
    return resultados

# [Motor de búsqueda multivariable]: Filtra una matriz exigiendo que cada fila cumpla todos los criterios de las variables seleccionadas.

def filtrar_filas_mv(grupo, posicion_variable_interes):
    resultados = []
    for fila in grupo:
        cumple_todas_variables = True
        for f in posicion_variable_interes:
            if fila[f[0]] != f[1]:
                cumple_todas_variables = False

        if cumple_todas_variables:
            resultados.append(fila)

    if resultados == []:
        print("No se encuentran filas con esta especificación.")
    return resultados

# [Control de capacidad]: Impide sobrepasar el límite máximo de cada grupo
def acceso_ingresar(total_grupox,max_grupo,grupo):
    if total_grupox < max_grupo:
        return True
    else:
        print("No se puede agregar más porque se alcanzó la máxima capacidad de",max_grupo,grupo +".")   
        return False

# [Captura estructurada]: Retorna una dirección como [calle, número, comuna]
def ingresar_direccion(contexto):
    avenida_calle = input( "Ingrese la avenida o calle del "+ contexto + ": ")
    numero = int(input("Ingrese el número del " + contexto + ": "))
    comuna = input("Ingrese la comuna del " + contexto + ": ")
    return [avenida_calle, numero, comuna]

# [Generador de clave primaria simple]: Asigna un ID correlativo (1, 2, 3...)
def ingresar_id(grupo):
    return len(grupo) + 1

# [Integridad referencial]: Lista los IDs existentes de oficinas o inmuebles y obliga al usuario a elegir uno válido antes de vincularlo al grupo cliente.

def elegir_id(mensaje, grupo):
    while True:
        print(mensaje)
        for i in grupo:
            print(i[0])
        id_seleccionado = int(input())

        for i in grupo:
            if id_seleccionado == i[0]:
                return id_seleccionado
        print("Opción inválida, solo los números disponibles, inténtelo de nuevo")

# [Generador de clave primaria diferenciada]: Incrementa el último ID de la matriz
# manteniendo la serie 10X para viviendas y 20X para bodegas/locales comerciales.

#Asigna un ID diferencial entre vivienda (10X) y bodega/local comercial (20X) para el nuevo inmueble
def v_bl(tipo_inmueble):
    id_todos = []
    for id_existente in tipo_inmueble:
        id_todos.append(id_existente[0])
    return id_todos[-1] + 1

# [Cálculo y estado financiero]: Suma los montos de la fuente elegida y retorna una lista para el reporte financiero [total_pesos, nombre_fuente, bandera_activo] de las comisiones.

def para_ing(parametros,mensaje):
    print("Ingresos totales de",mensaje + ":",sum(parametros))
    return [sum(parametros),mensaje,True]

# [Submenú dinámico de reportes]: Despliega un reporte financiero de las categorías de ventas o arriendos.

def reporte_v_o(grupo_venta_o_arriendo):
    print("Seleccione el reporte a visualizar:")
    maxima_posicion = len(grupo_venta_o_arriendo)-1
    while True:
        n = 0
        while n <= (maxima_posicion):
            print(n," ", grupo_venta_o_arriendo[n][0])
            n = n + 1
        op = int(input("Escoja una de las opciones: "))
        if 0 <= op <= (maxima_posicion):
            return para_ing([grupo_venta_o_arriendo[op][1]],grupo_venta_o_arriendo[op][0])
        else:
            print("Opción inválida, solo los números disponibles, inténtelo de nuevo")

# ------------------------------------------------------------------------------
# 3. CICLO PRINCIPAL DE NAVEGACIÓN (Interfaz de usuario por consola)
# ------------------------------------------------------------------------------
while True:
    print("====================================================")
    print("Bienvenidos al menú de la mejor inmobiliaria de Chile")
    print("=====================================================")

    opcion_principal = elegir_opciones("A continuación se mostrarán las alternativas de navegación:",["Solicitar datos","Registrar nuevos datos","Solicitar reporte de venta o arriendo","Salir del sistema"])

    # ==========================================================================
    # MÓDULO 1: CONSULTA DE DATOS (3 niveles de granularidad)
    # ==========================================================================
    if opcion_principal == "Solicitar datos":

        while True:
            print("......................................................")
            print("Menú de consulta de datos:")
            print("......................................................")

            #Paso 1: Definir el alcance de la búsqueda (Todo, un conjunto específico o 1 Fila)
            tipo_consulta = elegir_opciones("Escoja la opción del tipo de consulta sobre el grupo escogido:",["Ver todos los datos del grupo","Ver un conjunto de filas específico de un grupo","Ver 1 fila específica","Volver al menú principal"])

            if tipo_consulta == "Volver al menú principal":
                print("Volviendo al menú principal.")
                break

            #Paso 2: Seleccionar el grupo (Oficinas, Inmuebles, Contratos o Clientes)
            num_consulta = elegir_opciones("Escoja la opción para elegir uno de los grupos a consultar:",["Consultar oficinas registradas","Consultar inmuebles registrados","Consultar contratos de propietarios registrados","Consultar las visitas de clientes registrados","Volver a la selección de consultas"])

            if num_consulta == "Volver a la selección de consultas":
                continue

            #--- 1°Opción: Ver todas las filas de un grupo específico de datos ---
            if tipo_consulta == "Ver todos los datos del grupo":
                if num_consulta == "Consultar oficinas registradas":
                    print("Oficinas registradas:")
                    consultar(variable_oficina,oficinas)
                elif num_consulta == "Consultar inmuebles registrados":
                    print("Inmuebles registrados:")
                    consultar(variable_inmueble_tipo1,inmuebles_tipo1)
                    consultar(variable_inmueble_tipo2,inmuebles_tipo2)
                elif num_consulta == "Consultar contratos de propietarios registrados":
                    print("Contratos registrados:")
                    consultar(variable_contrato,contratos)
                elif num_consulta == "Consultar las visitas de clientes registrados":
                    print("Clientes registrados:")
                    consultar(variable_cliente,clientes)

            #--- 2°Opción: Ver un conjunto de filas específicas de un cierto grupo ---
            elif tipo_consulta == "Ver un conjunto de filas específico de un grupo":

                # Oficinas
                if num_consulta == "Consultar oficinas registradas":
                    direccion = input("Especifique la variable 'Dirección': ")
                    con_var = [1,direccion]
                    d_e = filtrar_filas(oficinas,con_var)
                    consultar(variable_oficina,d_e)

                # Inmuebles
                elif num_consulta == "Consultar inmuebles registrados":

                    tipo = elegir_opciones("Especifique la variable 'tipo':",["Vivienda","Bodega/Local comercial"])
                    if tipo == "Vivienda":
                        if preguntar_si_no("¿Quiere especificar también el subtipo de vivienda?"):
                            subtipo = elegir_opciones("Especifique el subtipo de vivienda:",["Casa","Departamento"])
                            con_var = [3,subtipo]
                            d_e = filtrar_filas(inmuebles_tipo1,con_var)
                            consultar(variable_inmueble_tipo1,d_e)
                        else:
                            consultar(variable_inmueble_tipo1, inmuebles_tipo1)

                    else:
                        if preguntar_si_no("¿Quiere especificar también si el inmueble es una bodega o un local comercial?"):
                            subtipo = elegir_opciones("Especifique el tipo de inmueble comercial:",["Bodega","Local comercial"])
                            con_var = [2,subtipo]
                            d_e = filtrar_filas(inmuebles_tipo2,con_var)
                            consultar(variable_inmueble_tipo2,d_e)
                        else:
                            consultar(variable_inmueble_tipo2, inmuebles_tipo2)

                # Contratos
                elif num_consulta == "Consultar contratos de propietarios registrados":
                    while True:
                        filtros = []
                        print("Seleccione al menos 1 variable para filtrar los contratos:")

                        if preguntar_si_no("¿Desea filtrar por 'Nombre del propietario'?"):
                            nombre = input("Especifique el 'Nombre del propietario': ")
                            filtros.append([1, nombre])

                        if preguntar_si_no("¿Desea filtrar por 'Fecha del contrato'?"):
                            fecha = pedir_fecha("de la firma del contrato")
                            filtros.append([4, fecha])

                        if filtros != []:
                            break
                        else:
                            print("Debe seleccionar al menos 1 variable. Inténtelo nuevamente.")

                    d_e = filtrar_filas_mv(contratos,filtros)
                    consultar(variable_contrato,d_e)

                # Clientes
                elif num_consulta == "Consultar las visitas de clientes registrados":
                    while True:
                        filtros = []
                        print("Seleccione al menos 1 variable para filtrar las visitas de clientes:")

                        if preguntar_si_no("¿Desea filtrar por 'Nombre del cliente'?"):
                            nombre = input("Ingrese el nombre del cliente: ")
                            filtros.append([1, nombre])
                        
                        if preguntar_si_no("¿Desea filtrar por 'Id_oficina'?"):
                            id_ofi = int(input("Ingrese el ID de la oficina: "))
                            filtros.append([2, id_ofi])

                        if preguntar_si_no("¿Desea filtrar por 'Id_inmueble'?"):
                            id_inm = int(input("Ingrese el ID del inmueble: "))
                            filtros.append([3, id_inm])

                        if preguntar_si_no("¿Desea filtrar por 'Tipo de contrato'?"):
                            contrato = elegir_opciones("Especifique el tipo de contrato:",["Exclusividad","Sin exclusividad"])
                            filtros.append([4, contrato])

                        if preguntar_si_no("¿Desea filtrar por 'Tipo de operación'?"):
                            operacion = elegir_opciones("Especifique el tipo de operación:",["Venta","Arriendo"])
                            filtros.append([6, operacion])

                        if preguntar_si_no("¿Desea filtrar por 'Fecha de visita'?"):
                            fecha = pedir_fecha("en que se realiza la visita del cliente")
                            filtros.append([7, fecha])

                        if filtros != []:
                            break
                        else:
                            print("Debe seleccionar al menos 1 variable. Inténtelo nuevamente.")

                    d_e = filtrar_filas_mv(clientes,filtros)
                    consultar(variable_cliente,d_e)

            #--- 3°Opción: Ver 1 fila específica de un cierto grupo ---
            elif tipo_consulta == "Ver 1 fila específica":
                #Oficina
                if num_consulta == "Consultar oficinas registradas":
                    vx = elegir_opciones("Especifique qué variable utilizar:",["Id_oficina","Gerente","Agente de venta"])
                    if vx == "Id_oficina":
                        i_Id_oficina = int(input("Ingrese un ID de la oficina: "))
                        con_var = [0,i_Id_oficina]
                    elif vx == "Gerente":
                        i_gerente = input("Ingrese un nombre de gerente: ")
                        con_var = [2,i_gerente]
                    else:
                        i_agente = input("Ingrese un nombre de agente de venta: ")
                        con_var = [3,i_agente]
                    d_e = filtrar_filas(oficinas,con_var)
                    consultar(variable_oficina,d_e)

                #Inmueble
                elif num_consulta == "Consultar inmuebles registrados":
                    tipo = elegir_opciones("Especifique la variable 'tipo':",["Vivienda","Bodega/Local comercial"])
                    vx = elegir_opciones("Especifique qué variable utilizar:",["Id_inmueble","Dirección"])

                    if vx == "Id_inmueble":

                        i_Id_inmueble = int(input("Ingrese un ID de inmueble: "))
                        con_var = [0,i_Id_inmueble]

                    else:

                        i_direccion = ingresar_direccion("del inmueble")
                        con_var = [1,i_direccion]

                    if tipo == "Vivienda":

                        d_e = filtrar_filas(inmuebles_tipo1,con_var)
                        consultar(variable_inmueble_tipo1,d_e)

                    else:

                        d_e = filtrar_filas(inmuebles_tipo2,con_var)
                        consultar(variable_inmueble_tipo2,d_e)

                #Contrato
                elif num_consulta == "Consultar contratos de propietarios registrados":

                    vx = elegir_opciones("Especifique qué variable utilizar:",["Id_contrato","RUT"])

                    if vx == "Id_contrato":

                        i_Id_contrato = int(input("Ingrese un ID del contrato: "))
                        con_var = [0,i_Id_contrato]  

                    else:

                        i_rut = input("Ingrese un RUT: ")
                        con_var = [2,i_rut]

                    d_e = filtrar_filas(contratos,con_var)
                    consultar(variable_contrato,d_e)  

                #Cliente
                elif num_consulta == "Consultar las visitas de clientes registrados":
                    i_Id_cliente = int(input("Ingrese un ID del cliente: "))
                    con_var = [0,i_Id_cliente]                        

                    d_e = filtrar_filas(clientes,con_var)
                    consultar(variable_cliente,d_e)  

    # ==========================================================================
    # MÓDULO 2: REGISTRO DE NUEVOS DATOS (Validación de tope y reglas de negocio)
    # ==========================================================================
    elif opcion_principal == "Registrar nuevos datos":
        while True:
            print("......................................................")
            print("Menú para registrar datos nuevos:")
            print("......................................................")

            llave_secundaria_registrar = elegir_opciones("Escoja una de las siguientes opciones:",["Nueva oficina","Nuevo inmueble","Nuevo contrato","Nueva visita","Volver al menú principal"])
            
            #--- 1°Opción: Nueva oficina ---
            if llave_secundaria_registrar == "Nueva oficina":

                if acceso_ingresar(len(oficinas),oficina_max,"oficinas"):

                    print("Registro de información de la oficina")
                    print("")

                    oficina = input("Introduzca la dirección de la sucursal de la oficina: ")
                    gerente_oficina = input("Introduzca el nombre del gerente de oficina: ")
                    agente_venta = input("Introduzca el nombre del agente de venta: ")

                    nueva_oficina = [[ingresar_id(oficinas),oficina,gerente_oficina,agente_venta]]

                    oficinas = guardar_y_confirmar(oficinas,variable_oficina,nueva_oficina,"oficinas","Oficina registrada con éxito")

            #--- 2°Opción: Nuevo inmueble ---
            elif llave_secundaria_registrar == "Nuevo inmueble":
                # Valida que la suma combinada de ambas matrices no supere inmueble_max (10)
                if acceso_ingresar(len(inmuebles_tipo1 + inmuebles_tipo2), inmueble_max, "inmuebles"):

                    print("Registro de la información general del inmueble")
                    print("")

                    direccion = ingresar_direccion("del inmueble")
                    superficie_m2 = int(input("Introduzca la superficie del inmueble (m^2): "))
                    valor_tasacion = float(input("Introduzca el valor de tasación del inmueble (UF): "))

                    print("")
                    print("Registro de la información específica del inmueble")
                    print("")

                    tipo_inmueble = elegir_opciones("Indique la opción del tipo de inmueble a registrar: ", ["Vivienda","Bodega/Local comercial"])

                    if tipo_inmueble == "Vivienda":

                        tipo = "Vivienda"

                        id_inmueble = v_bl(inmuebles_tipo1) # Asigna ID 102, 103...

                        subtipo_determinado = elegir_opciones("Indique el subtipo de la vivienda:", ["Casa","Departamento"])

                        estado_determinado = elegir_opciones("Especifica el estado de la vivienda:", ["Nueva","Usada"])                   
                            
                        n_habitaciones = int(input("Indique el número de habitaciones: "))
                        n_baños = int(input("Indique el número de baños: "))
                        n_cocinas = int(input("Indique el número de cocinas: "))

                        caract_fica = pedir_lista_opcional("¿Quiere agregar una característica específica del inmueble?","Ingrese la característica: ",None,False)

                        nueva_inmueble = [[id_inmueble,direccion,tipo,subtipo_determinado,estado_determinado,superficie_m2,valor_tasacion,n_habitaciones,n_baños,n_cocinas,caract_fica]]

                        inmuebles_tipo1 = guardar_y_confirmar(inmuebles_tipo1,variable_inmueble_tipo1,nueva_inmueble,"inmuebles","Inmueble registrado con éxito",len(inmuebles_tipo1 + inmuebles_tipo2))

                    else:
                        subgrupo_determinado = elegir_opciones("Indique si el inmueble es una bodega o local comercial:", ["Bodega","Local comercial"])
                        
                        id_inmueble = v_bl(inmuebles_tipo2) # Asigna ID 102, 103...

                        numero_puertas =  int(input("Indique el número de puertas de acceso: "))
                        ven_confirmada = elegir_opciones("Indique la presencia de ventanas (No/Sí): ", ["No","Sí"])
                        estructura_determinado = elegir_opciones("Especifica la estructura del inmueble:", ["Acondicionado","Planta libre"])

                        nueva_inmueble = [[id_inmueble,direccion,subgrupo_determinado,superficie_m2,valor_tasacion,numero_puertas,ven_confirmada,estructura_determinado]]

                        inmuebles_tipo2 = guardar_y_confirmar(inmuebles_tipo2,variable_inmueble_tipo2,nueva_inmueble,"inmuebles","Inmueble registrado con éxito",len(inmuebles_tipo1 + inmuebles_tipo2))

            #--- 3°Opción: Nuevo contrato ---
            elif llave_secundaria_registrar == "Nuevo contrato":

                if acceso_ingresar(len(contratos), contrato_max, "contratos"):

                    #Información del propietario que ofrecerá el inmueble
                    print("Registro de información del propietario y de su contrato en el que ingresó su inmueble")
                    print("")

                    nombre_propietario = input("Introduzca el nombre completo del propietario: ")
                    rut_propietario = input("Introduzca el RUT: ")

                    # Exige 1 teléfono obligatorio y permite hasta un máximo de 3
                    telefono = pedir_lista_opcional("¿Quiere introducir otro número de teléfono (máximo 3)?","Introduzca un número de teléfono del propietario: ",3,True)

                    fecha_contrato = pedir_fecha("en que fue firmado el contrato")

                    if preguntar_si_no("Indique si el plazo en que el contrato debe cumplirse está definido o no"):
                        plazo_contrato = int(input("Indique el plazo en 'meses': "))

                    else:
                        plazo_contrato = "Indefinido"

                    nuevo_contrato = [[ingresar_id(contratos),nombre_propietario,rut_propietario,telefono,fecha_contrato,plazo_contrato]]

                    contratos = guardar_y_confirmar(contratos,variable_contrato,nuevo_contrato,"contratos","Contrato registrado con éxito")

            #--- 4°Opción: Nueva cliente de visita ---
            elif llave_secundaria_registrar == "Nueva visita":
                if acceso_ingresar(len(clientes), cliente_max, "visitas"):

                    print("Registro de información de visita")
                    print("")

                    nombre_cliente = input("Ingrese nombre completo del cliente: ")

                    # Valida integridad referencial contra los IDs disponibles en oficinas e inmuebles
                    oficina_visitar = int(elegir_id("Ingrese el ID disponible de la oficina que el cliente visitó:",oficinas))

                    inmueble_elegir = elegir_opciones("Especifique el tipo de inmueble que al cliente le interesa:",["Vivienda","Bodega/Local comercial"])

                    if inmueble_elegir == "Vivienda":
                    
                        inmueble_interes = elegir_id("Ingrese el ID disponible del inmueble que el cliente quiere comprar o arrendar:",inmuebles_tipo1)

                    else:
                    
                        inmueble_interes = elegir_id("Ingrese el ID disponible del inmueble que el cliente quiere comprar o arrendar:",inmuebles_tipo2)

                    tipo_contrato = elegir_opciones("Especifique el tipo de contrato comercial a realizar:",["Exclusividad","Sin exclusividad"])

                    # Regla de negocio: Si hay exclusividad, cobra el 0.5% de la tasación (UF);
                    # de lo contrario, el monto queda marcado como 'Denegado'.
                    if tipo_contrato == "Exclusividad":
                        if inmueble_elegir == "Vivienda":
                        
                            for i in inmuebles_tipo1:
                                if i[0] == inmueble_interes:
                                    monto = i[6] * 0.5 / 100

                        else:
                            for i in inmuebles_tipo2:
                                if i[0] == inmueble_interes:
                                    monto = i[4] * 0.5 / 100
                        
                    else:
                        monto = "Denegado"

                    tipo_operacion = elegir_opciones("Especifique el tipo de operación: ",["Venta","Arriendo"])

                    fecha = pedir_fecha("de la visita del cliente")

                    comentario = pedir_lista_opcional("¿Quiere agregar algún comentario del cliente?","Ingrese el comentario: ",None,False)

                    nuevo_cliente= [[ingresar_id(clientes),nombre_cliente,oficina_visitar,inmueble_interes,tipo_contrato,monto,tipo_operacion,fecha,comentario]]

                    clientes = guardar_y_confirmar(clientes,variable_cliente,nuevo_cliente,"clientes","Cliente registrado con éxito")

            elif llave_secundaria_registrar == "Volver al menú principal":
                print("Volviendo al menú principal")
                break

    # ==========================================================================
    # MÓDULO 3: REPORTABILIDAD FINANCIERA Y CÁLCULO DE COMISIONES
    # ==========================================================================
    elif opcion_principal == "Solicitar reporte de venta o arriendo":

        # Estado inicial: [monto_base, nombre_fuente, hay_reporte_previo (True/False)].
        parametros_ingresos = [0, "", False]

        while True:

            print("Solicitud de reportabilidad")
            print("")
            
            opcion_reporte = elegir_opciones("Seleccione el reporte que desea visualizar:",["Volver al menú principal","Total de ingresos","Total de ingresos por ventas","Total de ingresos por arriendo","Ingresos de la oficina"])

            if opcion_reporte == "Volver al menú principal":
                print("Volviendo al menú principal")
                break

            # Suma global de todas las fuentes de ingresos.
            elif opcion_reporte == "Total de ingresos":

                parametros_ingresos = para_ing([total_ventas_casas,total_ventas_depto,total_arriendos_casas,total_arriendos_depto,total_ventas_bodega,total_arriendos_bodega,total_ventas_local,total_arriendos_local],"todos los inmuebles")
            
            # Desglose de ventas mediante las opciones del reporte [Fuente de ingresos, monto].
            elif opcion_reporte == "Total de ingresos por ventas":

                ventas = [["Total de ventas globales",(total_ventas_casas+total_ventas_depto+total_ventas_bodega+total_ventas_local)],["Total de ventas en casas",total_ventas_casas],["Total de ventas en departamentos",total_ventas_depto],["Total de ventas en bodegas",total_ventas_bodega],["Total de ventas en locales comerciales",total_ventas_local]]

                parametros_ingresos = reporte_v_o(ventas)

            # Desglose de arriendos mediante las opciones del reporte [Fuente de ingresos, monto].
            elif opcion_reporte == "Total de ingresos por arriendo":

                arriendos = [["Total de arriendos globales",(total_arriendos_casas+total_arriendos_depto+total_arriendos_bodega+total_arriendos_local)],["Total de arriendos en casas",total_arriendos_casas],["Total de arriendos en departamentos",total_arriendos_depto],["Total de arriendos en bodegas",total_arriendos_bodega],["Total de arriendos en locales comerciales",total_arriendos_local]]

                parametros_ingresos = reporte_v_o(arriendos)

            # Calcula las comisiones sobre la última fuente consultada.
            elif opcion_reporte == "Ingresos de la oficina":
                if parametros_ingresos[2]:
                    ingreso_gerente = comision_gerente * parametros_ingresos[0]
                    ingreso_agente = comision_agente * parametros_ingresos[0]
                    ingreso_comision = comision_venta * parametros_ingresos[0]

                    print("Ingresos de la oficina, de una fuente específica:")
                    print("")
                    print("Fuente:",parametros_ingresos[1])
                    print("Ingresos totales: ", parametros_ingresos[0])
                    print("Ingresos por comisión de gerente: ", ingreso_gerente)
                    print("Ingreso por comisión de agente: ", ingreso_agente)
                    print("Ingreso por comisión: ", ingreso_comision)
                    
                else:
                    print("No se ha especificado un ingreso ni su fuente.")

    # ==========================================================================
    # SALIDA DEL SISTEMA
    # ==========================================================================
    elif opcion_principal == "Salir del sistema":
        print("Adiós")
>>>>>>> e918a908ee5f0e8600b5e7f2d5e8c4f3d576ec6a
        break