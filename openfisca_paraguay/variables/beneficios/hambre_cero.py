from openfisca_core.model_api import *

from openfisca_paraguay.entities import Persona


class hambre_cero_valor_mensual(Variable):
    value_type = float
    entity = Persona
    label = "Valor monetario mensual del beneficio de alimentación escolar"
    definition_period = MONTH
    reference = [
        "https://www.gacetaoficial.gov.py/index/getDocumento/87422",  # Ley N° 7264/2024
        "https://www.gacetaoficial.gov.py/index/getDocumento/88319",  # Decreto N° 1584/2024
    ]
    documentation = """
    Promedio mensual del valor equivalente de las raciones del Programa Hambre Cero:
    valor diario x días de clase del año escolar / 12. El programa sirve una ración por día de
    clase (Decreto N° 1584/2024, art. 5), no todos los meses: el valor se reparte en los doce
    meses para dar un promedio, sin representar las vacaciones.

    Población: el Decreto N° 1584/2024 (art. 4) sirve a los estudiantes MATRICULADOS en educación
    inicial, escolar básica y media del sector público o privado subvencionado. La EPHC trimestral
    usada por openfisca-paraguay-data no contiene el módulo de educación (preguntas ED08, asistencia,
    y ED09, sector), por lo que la población se aproxima por la edad (5 a 18 años). Sustituir por la
    matrícula cuando los datos la contengan.
    """

    def formula(persona, period, parameters):
        edad = persona("edad", period)
        hambre_cero = parameters(period).beneficios_sociales.escolar.hambre_cero

        # Approximation of the enrolled population by age (see documentation)
        es_estudiante = (edad >= 5) & (edad <= 18)

        valor_mensual_promedio = hambre_cero.valor_diario * hambre_cero.dias_clase_anuales / 12

        return where(es_estudiante, valor_mensual_promedio, 0)
