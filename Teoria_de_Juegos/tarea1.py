import numpy as np
from itertools import product


# PARÁMETROS DEL MODELO
alpha = 1.0
beta  = 0.8
gamma = 0.6

delta = 1.0
theta = 0.5
lambda_costo = 1.0

E_max = 1.0
T_max = 1.0

# FUNCIÓN DE BENEFICIO
def beneficio(Ei, coop_i):
    """
    Ei     : emisiones de la ciudad i
    coop_i : indicador de cooperación (1 si coopera, 0 si no)
    """
    return delta * (1 - Ei / E_max) + theta * coop_i


# FUNCIÓN DE COSTO
def costo(Ti):
    """
    Ti : nivel de preparación tecnológica
    """
    return lambda_costo * (1 - Ti / T_max)

# FUNCIÓN DE UTILIDAD
def utilidad(i, estrategias, ciudades):
    
    estrategia_i = estrategias[i]
    coop_i = 1 if estrategia_i == 'C' else 0

    Ei = ciudades[i]['E']
    Ri = ciudades[i]['R']
    Ti = ciudades[i]['T']

    Bi = beneficio(Ei, coop_i)
    Ci = costo(Ti)

    beneficios_otras = []
    costos_otras = []
    riesgos_otras = []

    for j in range(len(ciudades)):
        if j != i:
            coop_j = 1 if estrategias[j] == 'C' else 0
            beneficios_otras.append(beneficio(ciudades[j]['E'], coop_j))
            costos_otras.append(costo(ciudades[j]['T']))
            riesgos_otras.append(ciudades[j]['R'])

    B_menos_i = np.mean(beneficios_otras)
    C_menos_i = np.mean(costos_otras)
    R_menos_i = np.mean(riesgos_otras)

    Ui = (
        alpha * (Bi + B_menos_i)
        - beta  * (Ci + C_menos_i)
        - gamma * (Ri + R_menos_i)
    )

    return Ui

# VERIFICACIÓN DE EQUILIBRIO DE NASH
def es_equilibrio_nash(perfil, ciudades):
    perfil = list(perfil)

    for i in range(len(ciudades)):
        utilidad_actual = utilidad(i, perfil, ciudades)

        for estrategia_alternativa in conjunto_estrategias:
            if estrategia_alternativa != perfil[i]:
                perfil_desviado = perfil.copy()
                perfil_desviado[i] = estrategia_alternativa

                if utilidad(i, perfil_desviado, ciudades) > utilidad_actual:
                    return False

    return True


ciudades = [
    {'E': 0.9, 'R': 0.6, 'T': 0.8},
    {'E': 0.7, 'R': 0.4, 'T': 0.6},
    {'E': 0.4, 'R': 0.8, 'T': 0.3}
]

conjunto_estrategias = ['A', 'C', 'Po']  # Adaptación, Cooperación, Po
todos_los_perfiles = list(product(conjunto_estrategias, repeat=3))


print("\n TODOS LOS PERFILES DE ESTRATEGIA Y UTILIDADES \n")

for perfil in todos_los_perfiles:
    print(perfil, end="  |  ")
    for i in range(3):
        print(f"U{i+1}={utilidad(i, perfil, ciudades):.3f}", end="  ")
    print()

print("\nPERFILES QUE CUMPLEN EQUILIBRIO DE NASH \n")

equilibrios_nash = []

for perfil in todos_los_perfiles:
    if es_equilibrio_nash(perfil, ciudades):
        equilibrios_nash.append(perfil)
        print("Equilibrio de Nash:", perfil)

print("\n RESUMEN FINAL")
print("Total de perfiles evaluados:", len(todos_los_perfiles))
print("Número de equilibrios de Nash encontrados:", len(equilibrios_nash))

