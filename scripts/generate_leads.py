
import csv
import argparse
import random
from datetime import datetime
# queremos crear un script que genere un archivo csv con datos simulados de clientes 

# cotas globales de rangos
EDAD_MIN=18
EDAD_MAX=75
INGRESOS_MIN=800000.0
INGRESOS_MAX=10000000.0

def generar_perfil_cliente():
    """
    Esta función debe generar UN solo cliente aleatorio.
    Tiene que devolver un diccionario o una lista con los datos:
    - Edad (ej: entre 18 y 75)
	- Ingresos (ej: entre 300k y 3M)
    - Monto Solicitado (dependiente del ingreso, ej: hasta 5 sueldos)
    - Historial_Morosidad (0 o 1, dale una probabilidad con random.choice)
    - Default (Target: 0 o 1. TIP: Hacé que dependa lógicamente de las otras variables!)       
    """
    edad = random.randint(EDAD_MIN, EDAD_MAX) 
    ingresos = round(random.uniform(INGRESOS_MIN, INGRESOS_MAX))
    # redondeamos 
    ingresos -= ingresos % 1000
    # puede pedir hasta 5 veces sus ingresos
    mult_sueldo = random.triangular(0.5, 5.0, 2.0)
    monto_solicitado = round(mult_sueldo * ingresos)
    
    # base de 15% 
    prob_morosidad = 0.15
    if edad < 25:
        prob_morosidad += 0.10
    elif edad > 60:
        prob_morosidad -= 0.05
    
    if ingresos > 5000000:
        prob_morosidad -= 0.08

    hist_morosidad = 1 if random.random() < prob_morosidad else 0

    # indicador default
    prob_default = 0.10

    if hist_morosidad == 1:
        prob_default += 0.40

    if mult_sueldo > 3.5:
        prob_default += 0.25

    if ingresos > 4000000 and mult_sueldo < 1.5:
        prob_default -= 0.09

    prob_default = max(0.01, min(0.99, prob_default))

    default = 1 if random.random() < prob_default else 0 
    
    cliente_dict = {
        "edad": edad,
        "ingresos": ingresos,
        "monto_solicitado": monto_solicitado,
        "hist_morosidad": hist_morosidad,
        "default": default
    }
    
    return cliente_dict

def guardar_csv(cantidad_filas, fecha):
    """
    Esta función recibe la cantidad de filas, llama a 'generar_perfil_cliente' 
    en un loop, y guarda todo en data/raw/
    """
    # TIP: Generá un nombre de archivo dinámico con la fecha de hoy
    # Ej: data/raw/leads_2026-04-20.csv
    filename = f"data/raw/leads_{fecha}.csv"
    with open(filename, mode='w', newline='') as csvfile:
        fieldnames = ["edad", "ingresos", "monto_solicitado", "hist_morosidad", "default"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for _ in range(cantidad_filas):
            writer.writerow(generar_perfil_cliente())
            
    
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generador de leads sintéticos")

    parser.add_argument("--filas", type=int, default=100, help="Cantidad de filas a generar")
    hoy = datetime.today().date().isoformat() 
    parser.add_argument("--fecha", type=str, default=hoy, help="Fecha del archivo CSV a generar")

    args = parser.parse_args()
    print(f"Generando {args.filas} perfiles de clientes...")
    
    guardar_csv(args.filas, args.fecha)
    
    print("Generación completada.")
