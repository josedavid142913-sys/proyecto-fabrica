form Base_datos_empleados import base_datos_empleados
form Empleado_modelo import Empleado_modelo


#creo la base empleados
obj_db_empleado_lista =base_datos_empleados()
#creo el objeto empleado que voy a guardar
obj_empleado = empleado_modelo("jose", "amaya", "109197329", "322761288")
obj_empleado2 = empleado_modelo("jesus", "perez", "8549124630", "3221973057")

#creo una lista para guardar masivamente
lista_nuevos_empleados =[obj_empleado2, obj_empleado]

#llamo el metodo de labase de datos que guarde el objeto
obj_db_empleado_lista.guardar_empleado(obj_empleado) #guardando un objeto
obj_db_empleado_lista.guardar_empleado(obj_empleado2)

obj_db_empleado_lista.extender_varios_empleados(lista_nuevos_empleados)

#imprimio toda la lista de empleados
obj_db_empleado_lista.imprimir_info()