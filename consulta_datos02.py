from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import and_ # se importa el operador and

from genera_tablas import Ciudad, Club, Jugador, Logro

from configuracion import cadena_base_datos

engine = create_engine(cadena_base_datos)

Session = sessionmaker(bind=engine)
session = Session()

jugadores = session.query(Jugador).join(Ciudad).filter(Ciudad.nombre=="Cuenca").all()

for c in jugadores:
    print(c)
