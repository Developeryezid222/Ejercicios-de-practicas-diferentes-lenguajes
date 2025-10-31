from random import randint

nombre = input('Cual es tu Nombre?')
Apellido = input('Cual es tu apellido?')
Empresa = input('Nombre de tu empresa?')
Extension_dominiio = input('Extension del dominio de la empresa?')

# normalizacion de los valores recibidos
nombre = nombre.strip().lower().replace('','')
Apellido = Apellido.strip().lower().replace('','')
Empresa = Empresa.strip().lower().replace('','')

# Generar Email
email = f'{nombre}{Apellido}{Empresa}{Extension_dominiio}'

print(f'''
      Hola {nombre}
      
      Tu nuevo email generado por el sistema es:
      {email}
      
      ! Felicidades!
      ''') 