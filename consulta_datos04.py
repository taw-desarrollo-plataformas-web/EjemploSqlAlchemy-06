from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, aliased
from sqlalchemy import and_ # se importa el operador and

from genera_tablas import Ciudad, Club, Jugador, Logro

from configuracion import cadena_base_datos

engine = create_engine(cadena_base_datos)

Session = sessionmaker(bind=engine)
session = Session()

jugadores = session.query(Jugador).join(Ciudad).filter(Ciudad.nombre=="Loja").all()
clubs = session.query(Club).join(Ciudad).filter(Ciudad.nombre=="Loja").all()


for c in jugadores:
    if c.club in clubs:
        print(c)
