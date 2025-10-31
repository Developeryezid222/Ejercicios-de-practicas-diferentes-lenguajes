from random import randint

nombre = input('Cual es Tu nombre?')
Apellido = input('Cual es tu apellido?')
anio_nacimiento = input('Cuale es tu año de nacimiento (YYYY)?')

#Normalizar los Valores

nombre_2 = nombre.strip().upper()[0:2]
apellido_2 = Apellido.strip().upper()[0:2]
anio_nacimiento =  anio_nacimiento.strip().upper()[0:2]

# Generar un Valor aleatorio
print('------------------------')
aleatorio = randint(1000 , 9999)

# Generamos el valor de ID unico
id_unico = f'{nombre_2}{apellido_2}{anio_nacimiento}{aleatorio}'

print(f'''Hola {nombre},
      Tu nuevo numero de Identificacion (ID) generado por el sistema es:
        {id_unico} 
        
      !Felicidades!
      
      ''')
