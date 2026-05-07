import numpy as np

def cargar_datos(ruta_archivo):
    """
    Carga los datos desde un archivo CSV utilizando NumPy.
    Parámetros:
        ruta_archivo (str): Ruta al archivo CSV.
    Retorna:
        np.ndarray: Matriz con los datos cargados.
    """
    datos = np.genfromtxt(ruta_archivo, delimiter=',', skip_header=1, dtype=str)
    return datos

if __name__ == "__main__":
    # Ruta relativa al archivo CSV dentro de la carpeta data
    ruta_archivo = 'C:/Users/Daniel/Desktop/Skillnest/Bootcamp/Core/retail-sales-analysis/retail-sales-analysis/data/retail_sales_dataset.csv'
    datos = cargar_datos(ruta_archivo)

    # Mostrar primeras filas para verificar
    print("Primeras 5 filas del dataset:")
    print(datos[:5])
