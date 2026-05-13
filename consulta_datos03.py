from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import and_ # se importa el operador and

from genera_tablas import Ciudad, Club, Jugador, Logro

from configuracion import cadena_base_datos

engine = create_engine(cadena_base_datos)

Session = sessionmaker(bind=engine)
session = Session()

clubs = session.query(Club).join(Ciudad).filter(Ciudad.nombre=="Quito").all()

for c in clubs:
    print(c)
