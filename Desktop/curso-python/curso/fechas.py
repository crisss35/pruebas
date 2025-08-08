
#* Fechas
#* Despues hacer un ejercicio para obtener los dias de una mes por ejemplo los dias que tiene agosto

from datetime import datetime, timedelta, time, date
import calendar

fechaHoy = datetime.now() #* Fecha y hora actual
print(fechaHoy.year) #* Año actual
print(fechaHoy.day) #* Dia actual
print(fechaHoy.hour) #* Hora actual desde 0 hasta 23, formato de 24 horas
# print(f"{fechaHoy.hour}:{fechaHoy.minute}:{fechaHoy.second}")
# print(f"{fechaHoy.year}-{fechaHoy.month}-{fechaHoy.day}")

timestamp = fechaHoy.timestamp()
print(timestamp)

#* Formatear la fecha en un formato mas amigable
#* Similar a date("Y-m-d", strtotime(fechaHoy)) en php
fechaFormat = fechaHoy.strftime("%Y-%m-%d")
print(fechaFormat)

fecha_actual = date.today()
print(fecha_actual) #* Obtener fecha actual en formato Y-m-d

horaFormat = fechaHoy.strftime("%H:%M:%S")
print(horaFormat)

añadir_dias = fechaHoy + timedelta(days=3)

fecha = date(2025, 8, 7)
print(fecha + timedelta(days=3))

# def obtenerDias(año, mes):
#     return calendar.monthrange(año, mes)[1] #* Numero de dias de un mes


# mes = 8
# if mes < 10:
#     mes = f"{mes:02d}"

# año = fechaHoy.strftime("%Y")

# dias_mes = range(1, obtenerDias(int(año), int(mes)) + 1)

# for dia in dias_mes:
#     if dia < 10:
#         dia = f"{dia:02d}" #* Maximo dos digitos, si falta uno agrega el 0 pero si ya estan los dos no hace nada
    
#     print(f"{año}-{mes}-{dia}")