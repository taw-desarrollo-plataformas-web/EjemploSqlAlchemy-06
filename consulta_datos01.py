from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import and_ # se importa el operador and

from genera_tablas import Ciudad, Club, Jugador, Logro

from configuracion import cadena_base_datos

engine = create_engine(cadena_base_datos)

Session = sessionmaker(bind=engine)
session = Session()

ciudades = session.query(Ciudad).all()
clubs = session.query(Club).all()
jugadores = session.query(Jugador).all()
logro = session.query(Logro).all()

for c in ciudades:
    print(c)

print("--------------------")
for c in clubs:
    print(c)

print("--------------------")
for c in jugadores:
    print(c)


print("--------------------")
for c in logro:
    print(c)
