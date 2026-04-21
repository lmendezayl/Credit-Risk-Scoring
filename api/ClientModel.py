from pydantic import BaseModel

class Client(BaseModel):
    edad: int
    ingresos: int
    monto_solicitado: int
    hist_morosidad: int
