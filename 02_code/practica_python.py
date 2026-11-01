#Importamos NumPy.
import numpy as np
#Creamos un arreglo numerico.
mediciones = np.array([0.65, 0.98, 0.89])
#Calculamos la media de las mediciones.
promedio = np.mean(mediciones)
#Calculamos la desviación estándar muestral
desviacion = np.std(mediciones, ddof=1)
#mostramos los resultados.
print("Mean:", promedio)
print("Sample SD:", desviacion)
