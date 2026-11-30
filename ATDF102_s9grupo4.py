#-----------------------------
#Avance 4
#-----------------------------

# Variables iniciales

#variable_oficina = [Id_oficina,Dirección,Gerente,Agente de venta]
variable_oficina = ["Id_oficina:","Dirección:","Gerente:","Agente de venta:"]

oficinas = [[1,"Estación Central","Carlos Pachenco","Fernando Lopez"],
            [2,"El bosque","Nicolas Andaluz","Roberto Paredes"]
            ]
total_oficinas = len(oficinas)
oficina_max = 10

#variable_inmueble_tipo1 = [Id_inmueble,Dirección:[avenida o calle,número,comuna],Tipo: Vivienda,Subtipo: Casa/Departamento,Estado: usada/nueva,Superficie(m^2),Tasa de tasación(UF),Número de habitaciones,Número de baños,Número de cocinas,Características específicas:[]]
#variable_inmueble_tipo2 = [Id_inmueble,Dirección:[avenida o calle,número,comuna],Tipo: Bodega/Local comercial,Superficie(m^2),Tasa de tasación(UF),Número de puertas de acceso,¿Tiene ventanas?: Si/No,Estructura: acondicionado/planta libre]
variable_inmueble_tipo1 = ["Id_inmueble:","Dirección:","Tipo:","Subtipo:","Estado:","Superficie(m^2):","Tasa de tasación(UF):","Número de habitaciones:","Número de baños:","Número de cocinas:","Características específicas:"]
variable_inmueble_tipo2 = ["Id_inmueble:","Dirección:","Tipo:","Superficie(m^2):","Tasa de tasación(UF):","Número de puertas de acceso:","¿Tiene ventanas?:","Estructura:"]

inmuebles_tipo1 = [[1,["Avenida Vitacura",4380,"Vitacura"],"Vivienda","Departamento","Usada",120,540,4,2,1,[]]]
inmuebles_tipo2 = [[1,["Calle Alonso de Córdova",5870,"Las Condes"],"Bodega",95,1770,2,"Si","acondicionado"]]
total_inmueble = len(inmuebles_tipo1 + inmuebles_tipo2)
inmueble_max = 10 #Total entre ambos tipos de imuebles

#variable_contrato = [Id_contrato,Nombre del propietario,RUT,Número de teléfono (máximo 3): [],Fecha del contrato:[día,mes,año],Plazo del contrato: en meses o indefinido]
variable_contrato = ["Id_contrato:","Nombre del propietario:","RUT:","Número de teléfono:","Fecha del contrato:","Plazo del contrato:"]

contratos = [[1,"Sebastián Ignacio Valdés Rojas","14903221K",[56223456789,56221454508],[15,1,2026],12],
            [2,"Rodrigo Esteban Castillo Navarro","108563415",[56227119034],[23,2,2025],"indefinido"]
            ]
total_contratos = len(contratos)
contrato_max = 10

#variable_cliente_exclusividad = [Id_cliente,Nombre del cliente,Id_oficina,Id_inmueble,Tipo de contrato: Exclusividad/Sin exclusividad,Monto 0.5% (UF): Solo si tiene exclusividad, sino, queda 'denegado',Tipo de operación: Arriendo/Venta,Fecha de visita a la oficina: [día,mes,año],Comentarios: []]
variable_cliente = ["Id_cliente:","Nombre del cliente:","Id_oficina:","Id_inmueble:","Tipo de contrato:","Monto 0.5% (UF):","Tipo de operación:","Fecha de visita a la oficina:","Comentarios:"]

clientes = [[1,"Benjamin Nicolas Castro Rojas",1,2,"Exclusividad",8.85,"Arriendo",[13,2,2025],[]],
            [2,"Sarah Fernanda Flores Valdez",2,1,"Sin exclusividad","Denegado","Venta",[15,11,2025],["La casa debe ser amarilla"]]
            ]
total_visitas = len(clientes)
cliente_max = 10

# --- Acumuladores financieros precargados (en pesos) ---
total_ventas_casas = 300000000
total_arriendos_casa = 100000000

total_ventas_depto = 200000000
total_arriendos_depto = 60000000

total_ventas_bodega = 500000000
total_arriendos_bodega = 0

total_ventas_local = 0
total_arriendos_local = 600000000

comisión_gerente = 0.1
comisión_agente = 0.3
comisión_venta = 0.3

#-----------------------------
#Funciones
#-----------------------------

#Vizualizar la consulta de uno o más filas:

def consultar(grupo,datos):
    for fila in datos:
        for p in range(len(grupo)):
            print(grupo[p],fila[p])
        print()

# Pregunta de Sí (1) o No (0) con validación:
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
            print("Opción inválida, solo se acepta 1 o 0, inténtelo denuevo.")

# Elegir entre opciones de una lista con validación:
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
            print("Opción inválida, solo los números disponibles, inténtelo denuevo")
            print()


# Pedir una fecha y devolverla como lista:
def pedir_fecha(contexto):
    dia = int(input("Ingrese el día " + contexto + ": "))
    mes = int(input("Ingrese el mes " + contexto + ": "))
    anio = int(input("Ingrese el año " + contexto + ": "))
    return [dia, mes, anio]

# Filtrar filas entorno a 1 variable:
def filtrar_filas(grupo,posicion_variable_interes):
    resultados = []
    for fila in grupo:
        if fila [posicion_variable_interes[0]] == posicion_variable_interes[1]:
            resultados.append(fila)

    if resultados == []:
        print("No se encuentran filas con esta especificación.")
    return resultados

# Filtrar filas entorno a más de 1 variable:
def filtrar_filas_mv(grupo, posicion_variable_interes):
    resultados = []
    for fila in grupo:
        cumple_todas_variables = True

        for f in posicion_variable_interes:
            if fila [f[0]] != f[1]:
                cumple_todas_variables = False

        if cumple_todas_variables:
            resultados.append(fila)

    if resultados == []:
        print("No se encuentran filas con esta especificación.")
    return resultados

#Acceso para ingresar a la integración de nuevos datos
def acceso_ingresar(total_grupox,max_grupo,grupo):
    if total_grupox <= max_grupo:
        return True
    else:
        print("No se puede agregar más porque se alcanzó la máxima capacidad de",max_grupo,grupo +".")   
        return False

#Ingresar un id de otro grupo para una nueva fila de clientes

def ingresar_id(grupo):
    return len(grupo) + 1

#-----------------------------
#Menú principal
#-----------------------------
while True:
    print("====================================================")
    print("Bienvenidos al menú de la mejor inmobiliaria de Chile")
    print("=====================================================")
    print("A continuación se mostrarán las alternativas de navegación: ")
    print("1. Solicitar datos")
    print("2. Registrar nuevos datos")
    print("3. Solicitar reporte de venta o arriendo")
    print("0. Salir del sistema")
    print("=====================================================")
    opcion_principal = int(input("Seleccione la alternativa que desea: "))
    print("************************************************")


    #consulta de datos
    if opcion_principal == 1:

        while True:
            print("......................................................")
            print("Menú de consulta de datos:")
            print("......................................................")
            print("Escoja la opción del tipo de consulta sobre el grupo escogído:")
            print("1. Ver todos los datos del grupo")
            print("2. Ver un conjunto de filas específico de un grupo")
            print("3. Ver 1 fila específica")
            print("0. Volver al menú principal")

            tipo_consulta = int(input("Seleccione una opción: "))

            if tipo_consulta == 0:
                print("Volviendo al menu principal.")
                break
            elif tipo_consulta != 1 and tipo_consulta != 2 and tipo_consulta != 3:
                print("La opción es inválida, inténtelo de nuevo")
                continue

            while True:
                print("Escoja la opción para elegir uno de los grupos a consultar:")
                print("1. Consultar oficinas registradas")
                print("2. Consultar inmuebles registrados")
                print("3. Consultar contratos de propietarios registrados")
                print("4. Consultar las visitas de clientes registrados")
                print("0. Volver a la selección de consultas")
                num_consulta = int(input("Seleccione una opción: "))
                if num_consulta == 0 or num_consulta == 1 or num_consulta == 2 or num_consulta == 3 or num_consulta == 4:
                    break
                else:
                    print("La opción es inválida, inténtelo de nuevo")

            if num_consulta == 0:
                continue

            #Ver todas las filas de un grupo específico de datos
            if tipo_consulta == 1:
                if num_consulta == 1:
                    print("Oficinas registradas:")
                    consultar(variable_oficina,oficinas)
                elif num_consulta == 2:
                    print("Inmuebles registrados:")
                    consultar(variable_inmueble_tipo1,inmuebles_tipo1)
                    consultar(variable_inmueble_tipo2,inmuebles_tipo2)

                elif num_consulta == 3:
                    print("Contratos registrados:")
                    consultar(variable_contrato,contratos)

                elif num_consulta == 4:
                    print("Clientes registrados:")
                    consultar(variable_cliente,clientes)
                
            #Ver un conjunto de filas específico de un cierto grupo
            elif tipo_consulta == 2:

                # Oficinas
                if num_consulta == 1:
                    direccion = input("Especifique la variable 'Dirección': ")
                    con_var = [1,direccion]
                    d_e = filtrar_filas(oficinas,con_var)
                    consultar(variable_oficina,d_e)

                # Inmuebles
                elif num_consulta == 2:
                    mensaje = "Especifique si deseea consultar un grupo de imuebles que comparten cliente o solo caracteristicas propias (como tipo de inmueble):"
                    opcion = preguntar_si_no(mensaje)
                    if opcion:
                        cliente_inmueble = int(input("Especifíca el id del cliente:"))
                        con_var = [4,cliente_inmueble]
                        todos_inmueble = inmuebles_tipo1 + inmuebles_tipo2
                        d_e = filtrar_filas(todos_inmueble,con_var)

                        consultar(todos_inmueble,d_e)

                    else:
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
                elif num_consulta == 3:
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
                elif num_consulta == 4:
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

            #Ver 1 fila específica de un cierto grupo
            elif tipo_consulta == 3:
                #Oficina
                if num_consulta == 1:
                    vx = elegir_opciones("Especifique que variable utilizar:",["Id_oficina","Gerente","Agente de venta"])
                    if vx == "Id_oficina":
                        i_Id_oficina = int(input("Ingrese un id de la oficina:"))
                        con_var = [0,i_Id_oficina]
                    elif vx == "Gerente":
                        i_gerente = input("Ingrese un nombre de gerente:")
                        con_var = [2,i_gerente]
                    else:
                        i_agente = input("Ingrese un nombre de agente de venta:")
                        con_var = [3,i_agente]
                    d_e = filtrar_filas(oficinas,con_var)
                    consultar(variable_oficina,d_e)

                #Inmueble
                elif num_consulta == 2:
                    tipo = elegir_opciones("Especifique la variable 'tipo':",["Vivienda","Bodega/Local comercial"])
                    vx = elegir_opciones("Especifique que variable utilizar:",["Id_inmueble","Dirección"])

                    if vx == "Id_inmueble":
                        i_Id_inmueble = int(input("Ingrese un id de inmueble:"))
                        con_var = [0,i_Id_inmueble]
                    else:
                        calle_b = input("Ingrese la calle o avenida del inmueble:")
                        num_b = int(input("Ingrese el número del inmueble:"))
                        comuna_b = input("Ingrese la comuna del inmueble:")
                        i_direccion = [calle_b, num_b, comuna_b]
                        con_var = [1,i_direccion]

                    if tipo == "Vivienda":
                        d_e = filtrar_filas(inmuebles_tipo1,con_var)
                        consultar(variable_inmueble_tipo1,d_e)
                    else:
                        d_e = filtrar_filas(inmuebles_tipo2,con_var)
                        consultar(variable_inmueble_tipo2,d_e)

                #Contrato
                elif num_consulta == 3:
                    vx = elegir_opciones("Especifique que variable utilizar:",["Id_contrato","RUT"])

                    if vx == "Id_contrato":
                        i_Id_contrato = int(input("Ingrese un id del contrato:"))
                        con_var = [0,i_Id_contrato]                        
                    else:
                        i_rut = input("Ingrese un RUT:")
                        con_var = [2,i_rut]

                    d_e = filtrar_filas(contratos,con_var)
                    consultar(variable_contrato,d_e)  

                #Visita
                elif num_consulta == 4:
                    i_Id_cliente = int(input("Ingrese un id del cliente:"))
                    con_var = [0,i_Id_cliente]                        

                    d_e = filtrar_filas(clientes,con_var)
                    consultar(variable_cliente,d_e)  

            else:
                print("Opción de consulta no válida.")


    #registrar nuevos datos
    elif opcion_principal == 2:
        while True:
            print("......................................................")
            print("Menú para registrar datos nuevos:")
            print("......................................................")
            print("Escoja una de las siguientes opciones:")
            print("1. Nueva oficina")
            print("2. Nuevo inmueble")
            print("3. Nuevo contrato")
            print("4. Nueva visita")
            print("0. Volver al menú principal")

            llave_secundaria_registrar = int(input("Seleccione la opción que desea (para volver al menú ingrese '0'): "))
            
            #Nueva oficina
            if llave_secundaria_registrar == 1:

                if acceso_ingresar(total_oficinas,oficina_max,"oficinas"):

                    print("Registro de información de la oficina")
                    print("")

                    oficina = input("Introduzca la dirección de la sucursal de la oficina: ")
                    gerente_oficina = input("Introduzca el nombre del gerente de oficina: ")
                    agente_venta =input("Introduzca el nombre del agente de venta: ")

                    nueva_oficina = [[total_oficinas+1,oficina,gerente_oficina,agente_venta]]

                    consultar(variable_oficina,nueva_oficina)

                    oficinas = oficinas + nueva_oficina

                    print("===============================================")
                    print("Oficina registrada con éxito: ")
                    print("===============================================")
                    print()

                    print("Número actualizado de oficinas:",len(oficinas))

            #Nuevo inmueble
            elif llave_secundaria_registrar == 2:
                if acceso_ingresar(total_inmueble,inmueble_max,"inmuebles"):

                    print("Registro de la información general del inmueble")
                    print("")
                    
                    calle = input("Introduzca la calle del inmueble: ")
                    numero = int(input("Introduzca el número del inmueble: "))
                    comuna = input("Introduzca la comuna del inmueble: ")

                    direccion = [calle,numero,comuna]
                    superficie_m2 = int(input("Introduzca la superficie del inmueble (m^2): "))
                    valor_tasación = float(input("Introduzca el valor de tasación del inmueble (UF): "))

                    print("")
                    print("Registro de la información específica del inmueble")
                    print("")

                    tipo_inmueble = elegir_opciones("Indica la opción del tipo de inmueble a registrar: ", ["Vivienda","Bodega/Local comercial"])

                    if tipo_inmueble == 0:

                        tipo = "Vivienda"

                        subtipo_indeterminado = elegir_opciones("Indica el subtipo de la vivienda:", ["Casa","Departamento"])
                        if subtipo_indeterminado == 0:
                            subtipo_determinado = "Casa"
                        else:
                            subtipo_determinado = "Departamento"  

                        estado_indeterminado = elegir_opciones("Especifíca el estado de la vivienda:", ["Nueva","Usada"]):
                        if estado_indeterminado == 0:
                            estado_determinado = "Nueva"
                        else:
                            estado_determinado = "Usada"                        
                            
                        n_habitaciones = int(input("Indica el número de habitaciones: "))
                        n_baños = int(input("Indica el número de baños: "))
                        n_cocinas = int(input("Indica el número de cocinas: "))

                        caract_fica = []
                        while True:
                            nueva_características = input("Opcionalmente, introduzca al menos 1 característica específica del inmueble, en caso contrario o ya introdujo suficientes características, no escriba nada: ")
                            caract_fica.append(nueva_características)
                            if nueva_características == "":
                                break

                        print("===============================================")
                        print("Inmueble registrado con éxito: ")
                        print("===============================================")
                        print()

                        nueva_inmueble = [[len(inmuebles_tipo1)+1,direccion,tipo,subtipo_determinado,estado_determinado,superficie_m2,valor_tasación,n_habitaciones,n_baños,n_cocinas,caract_fica]]

                        consultar(variable_inmueble_tipo1,nueva_inmueble)

                        inmuebles_tipo1 = inmuebles_tipo1 + nueva_inmueble


                    else:
                        subgrupo_indeterminado = elegir_opciones("Indica si el inmueble es una bodega o local comercial:", ["Bodega","Local comercial"])

                        if subgrupo_indeterminado == 0
                            subgrupo_determinado = "Bodega"
                        else:
                            subgrupo_determinado = "Local comercial"

                        numero_puertas =  int(input("Indica el número de puertas de acceso: "))
                        ventanas = input("Indica la presencia de ventanas (Sí/No): ")

                        ventanas = elegir_opciones("Indica la presencia de ventanas (No/Sí): ", ["No","Sí"])

                        if ventanas == 0:
                            ven_confimada = "No"

                        else:
                            ven_confimada = "Sí"

                        estructura_indeterminado = elegir_opciones("Especifica la estructura del inmueble:", ["Acondicionado","Planta libre"])

                        if estructura_indeterminado == 0:
                            estructura_determinado = "Acondicionado"
                        else:
                            estructura_determinado = "Planta libre"

                        nueva_inmueble = [[len(inmuebles_tipo2)+1,direccion,subgrupo_determinado,superficie_m2,valor_tasación,numero_puertas,ven_confimada,estructura_determinado]]

                        consultar(variable_inmueble_tipo2,nueva_inmueble)

                        inmuebles_tipo2 = inmuebles_tipo2 + nueva_inmueble

                        print("===============================================")
                        print("Inmueble registrado con éxito: ")
                        print("===============================================")
                        print()

                    print("Número actualizado de inmuebles:",len(inmuebles_tipo1 + inmuebles_tipo2))
            #Nuevo contrato
            elif llave_secundaria_registrar == 3:

                if acceso_ingresar(total_contratos,contrato_max,"contratos"):


                    #Información del propietario que ofrecerá el inmueble
                    print("Registro de información del propietario y de su contrato en el que ingresó su inmueble")
                    print("")

                    nombre_propietario = input("Introduzca el nombre completo del propietario: ")
                    rut_propietario = input("Introduzca el RUT: ")

                    cantidad_telefono = 1
                    telefono = [int(input("Introduzca el número de contacto del propietario: "))]
                    while cantidad_telefono <= 3:
                        print("Cantidad actual de números de teléfono:",cantidad_telefono)

                        if preguntar_si_no("¿Quiere introducir otro número de teléfono (máximo 3)?:"):
                            respuesta_telefono = int(input("Introduce otro número de teléfono:"))
                            telefono.append(respuesta_telefono)
                            cantidad_telefono = cantidad_telefono + 1
                        else:
                            break

                    fecha_contrato = pedir_fecha("en que fue firmado el contrato")

                    if preguntar_si_no("Indique si el plazo en que el contrato debe cumplirse esta definido o no"):
                        plazo_contrato = input("Indique el plazo en 'meses':")

                    else:
                        plazo_contrato = "Indefinido"

                    plazo_contrato = int(input("Introduzca el plazo del contrato, indicando las unidades de tiempo (meses) o, si el plazo no está fijado, escriba 'indefinido': "))

                    nuevo_contrato = [len(inmuebles_tipo2)+1,nombre_propietario,rut_propietario,telefono,fecha_contrato,plazo_contrato]
                    
                    contratos = contratos + nuevo_contrato

                    print("===============================================")
                    print("Contrato registrado con éxito: ")
                    print("===============================================")
                    print()

                    print("Número actualizado de contratos:",len(contratos))


            #Nueva visita del cliente
            elif llave_secundaria_registrar == 4:
                if acceso_ingresar(total_visitas,cliente_max,"visitas"):

                    print("Registro de información de visita")
                    print("")

                    nombre_cliente = input("Ingrese nombre completo del cliente: ")

                    oficina_visitar = ingresar_id(oficinas)

                    inmueble_elegir = elegir_opciones("Especifique el tipo de inmueble que el cliente le interesa:",["Vivienda","Bodega/Local comercial"])

                    if inmueble_elegir == "Vivienda":
                    
                        t_i = inmuebles_tipo1

                    else:
                    
                        t_i = inmuebles_tipo2

                    inmueble_interes = ingresar_id(t_i)

                    tipo_contrato = elegir_opciones("Especifique el tipo de contrato comercial a realizar:",["Exclusividad","Sin exclusividad"])

                    if tipo_contrato == "Exclusividad":
                        if inmueble_elegir == "Vivienda":
                        
                            for i in inmuebles_tipo1:
                                if i[0] == inmueble_interes:
                                    monto = i[6] * 0.5 / 100

                        else:
                            for i in inmuebles_tipo2:
                                if i[0] == inmueble_interes:
                                    monto = i[4] * 0.5 / 100
                        
                            t_i = inmuebles_tipo2

                    else:
                        monto = "Denegado"

                    tipo_operación = elegir_opciones("Especifique el tipo de operación: ",["Venta","Arriendo"])

                    fecha = pedir_fecha("de la visita del cliente")

                    comentario = []

                    while True:
                        if preguntar_si_no("¿Quiere agregar algún comentario del cliente?:"):

                            comentario_nuevo = input("Ingrese el comentario:")
                            comentario.append(comentario_nuevo)

                        else:
                            break

                    nuevo_cliente= [[len(clientes)+1,nombre_cliente,oficina_visitar,inmueble_interes,tipo_contrato,monto,tipo_operación,fecha,comentario]]

                    clientes = clientes + nuevo_cliente

                    print("===============================================")
                    print("Cliente registrado con éxito: ")
                    print("===============================================")
                    print()

                    print("Número actualizado de clientes:",len(clientes))

            elif llave_secundaria_registrar == 0:
                print("Volviendo al menú principal")
                break


    #Solicitar reporte de ventas o arriendos
    elif opcion_principal == 3:

        ingreso = total_ventas_casas + total_arriendos_casa + total_ventas_depto + total_arriendos_depto + total_ventas_bodega + total_arriendos_bodega + total_ventas_local + total_arriendos_local
        fuente_ingresos = "todos los inmuebles"

        while True:

            total_casa = total_ventas_casas + total_arriendos_casa
            total_depto = total_ventas_depto + total_arriendos_depto
            total_bodega = total_ventas_bodega + total_arriendos_bodega
            total_local = total_ventas_local + total_arriendos_local
            
            print("Solicitud de reportabilidad")
            print("")

            print("Seleccione el reporte que desea visualizar: ")
            print("")
            
            print("1. Total de ingresos: ")
            print("2. Total de ingresos por ventas: ")
            print("3. Total de ingresos por arriendo: ")
            print("4. Ingresos de la oficina: ")
            print("0. Volver al menú principal.")
            print("")
            opcion_reporte = int(input("Alternativa seleccionada: "))
            print("")
            
            if opcion_reporte == 1:
                ingreso = total_casa + total_depto + total_bodega + total_local
                fuente_ingresos = "todos los inmuebles"
                print("Los ingresos totales son: ",ingreso)

            elif opcion_reporte == 2:
                print("Seleccione el reporte a visualizar: ")
                print("")
                print("1. Total de ventas globales")
                print("2. Total de ventas en casas")
                print("3. Total de ventas en departamentos")
                print("4. Total de ventas en bodegas")
                print("5. Total de ventas en locales comerciales")
                alternativa_reporte = int(input("Alternativa seleccionada: "))
                
                if alternativa_reporte == 1:
                    ingreso = total_ventas_casas + total_ventas_depto + total_ventas_bodega + total_ventas_local
                    fuente_ingresos = "todos los inmuebles vendidos"

                    print("Ingresos totales en ventas: ",ingreso)

                elif alternativa_reporte == 2:
                    ingreso = total_ventas_casas
                    fuente_ingresos = "las ventas de casas"
                    print("Ingresos totales en ventas de casas: ",ingreso)

                elif alternativa_reporte == 3:
                    ingreso = total_ventas_depto
                    fuente_ingresos = "las ventas de departamentos"
                    print("Ingresos totales en ventas de departamentos: ",ingreso)

                elif alternativa_reporte == 4:
                    ingreso = total_ventas_bodega
                    fuente_ingresos = "las ventas de bodegas"
                    print("Ingresos totales en ventas de bodegas: ",ingreso)

                elif alternativa_reporte == 5:
                    ingreso = total_ventas_local
                    fuente_ingresos = "las ventas de locales comerciales"
                    print("Ingresos totales en ventas de locales comerciales: ",ingreso)
            
            elif opcion_reporte == 3:
                print("Seleccione el reporte a visualizar: ")
                print("")
                print("1. Total de arriendos globales")
                print("2. Total de arriendo en casas")
                print("3. Total de arriendo en departamentos")
                print("4. Total de arriendo en bodegas")
                print("5. Total de arriendo en locales comerciales")
                alternativa_reporte = int(input("Alternativa seleccionada: "))
                
                if alternativa_reporte == 1:
                    ingreso = total_arriendos_casa + total_arriendos_depto + total_arriendos_bodega + total_arriendos_local
                    fuente_ingresos = "los arriendos de todos los inmuebles"
                    print("Ingresos totales en arriendos: ",ingreso)
                elif alternativa_reporte == 2:
                    ingreso = total_arriendos_casa
                    fuente_ingresos = "los arriendos de casas"
                    print("Ingresos totales en arriendos de casas: ",ingreso)
                elif alternativa_reporte == 3:
                    ingreso = total_arriendos_depto
                    fuente_ingresos = "los arriendos de departamentos"
                    print("Ingresos totales en arriendos de departamentos: ",ingreso)
                elif alternativa_reporte == 4:
                    ingreso = total_arriendos_bodega
                    fuente_ingresos = "los arriendos de las bodegas"
                    print("Ingresos totales en arriendos de bodegas: ",ingreso)
                elif alternativa_reporte == 5:
                    ingreso = total_arriendos_local
                    fuente_ingresos = "los arriendos de los locales comerciales"
                    print("Ingresos totales en arriendos de locales comerciales: ",ingreso)

            elif opcion_reporte == 4:
                ingreso_gerente = comisión_gerente * ingreso
                ingreso_agente = comisión_agente * ingreso
                ingreso_comisión = comisión_venta * ingreso
            
                print("Los ingresos de la oficina, según los ingresos de " + fuente_ingresos + " son: ")
                print("Ingresos totales: ", ingreso)
                print("Ingresos por comisión de gerente: ", ingreso_gerente)
                print("Ingreso por comisión de agente: ", ingreso_agente)
                print("Ingreso por comisión: ", ingreso_comisión)

            elif opcion_reporte == 0:
                print("Volviendo al menú principal")
                break
            
            else:
                print("La opción que ha ingresado no es válida")


    #apagar
    elif opcion_principal ==0:
        print("Adiós")
        break


    else:
        print("La opción ingresada es inválida, inténtelo de nuevo")