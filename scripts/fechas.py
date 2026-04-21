from pathlib import Path
from datetime import datetime, date
# queremos iterar sobre los csv de data/raw y sacar el que tiene fecha mas reciente
def most_recent_date() -> str:
    raw_path = 'data/raw'
    p = Path(raw_path)
    fechas = []
    for file in p.iterdir():
        fecha_str = file.stem[6:]
        fechas.append(date.fromisoformat(fecha_str))
    fechas.sort()
    return str(fechas[-1])

if __name__ == "__main__":
   most_recent_date()
