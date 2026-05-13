from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# se importa la clase(s) del
# archivo genera_tablas
from genera_tablas import Ciudad, Club, Jugador, Logro

# se importa información del archivo configuracion
from configuracion import cadena_base_datos
# se genera enlace al gestor de base de
# datos
# para el ejemplo se usa la base de datos
# sqlite
engine = create_engine(cadena_base_datos)

Session = sessionmaker(bind=engine)
session = Session()

lista_ciudades = [Ciudad(nombre="Loja"), Ciudad(nombre="Quito"), Ciudad(nombre="Guayaquil"), Ciudad(nombre="Cuenca")]

for l in lista_ciudades:
    session.add(l)

session.commit()

print("Fin")
