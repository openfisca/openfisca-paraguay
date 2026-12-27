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
    inicial, escolar básica y media del sector público o privado subvencionado. Cuando la asistencia
    escolar está informada (`asistencia_escolar_informada`, p. ej. EPHC anual, preguntas ED08 y ED09),
    el beneficio va a quienes asisten a esos niveles y sectores (`asiste_educacion_hambre_cero`; la
    asistencia aproxima la matrícula). Si no lo está, la población se aproxima por la edad (5 a 18 años).
    """

    def formula(persona, period, parameters):
        edad = persona("edad", period)
        hambre_cero = parameters(period).beneficios_sociales.escolar.hambre_cero

        informada = persona("asistencia_escolar_informada", period)
        asiste = persona("asiste_educacion_hambre_cero", period)

        # Enrolled population: reported attendance, otherwise approximated by age (see documentation)
        es_estudiante = where(informada, asiste, (edad >= 5) & (edad <= 18))

        valor_mensual_promedio = hambre_cero.valor_diario * hambre_cero.dias_clase_anuales / 12

        return where(es_estudiante, valor_mensual_promedio, 0)


class asiste_educacion_hambre_cero(Variable):
    value_type = bool
    entity = Persona
    label = "Asiste a educación inicial, escolar básica o media en una institución pública o privada subvencionada"
    definition_period = MONTH
    reference = "https://www.gacetaoficial.gov.py/index/getDocumento/88319"  # Decreto N° 1584/2024, art. 4
    documentation = """
    Población del Programa Hambre Cero (Decreto N° 1584/2024, art. 4: estudiantes matriculados en los
    niveles de educación inicial, educación escolar básica y educación media, en instituciones del sector
    público o privado subvencionado). En la EPHC: ED08 en 1-7, 10 u 11 (inicial, escolar básica, media
    científica, técnica o abierta, básica bilingüe y media para jóvenes y adultos, educación especial,
    grado especial) y ED09 en 1 (público) o 3 (privado subvencionado). Solo cuenta si
    `asistencia_escolar_informada` es verdadero.
    """


class asistencia_escolar_informada(Variable):
    value_type = bool
    entity = Persona
    label = "La asistencia escolar de la persona está informada (si no, Hambre Cero se aproxima por la edad)"
    definition_period = MONTH
