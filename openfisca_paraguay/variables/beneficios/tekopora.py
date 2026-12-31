from openfisca_core.model_api import *

from openfisca_paraguay.entities import Familia, Persona


class tekopora_monto_total(Variable):
    value_type = float
    entity = Familia
    label = "Monto mensual de transferencia Tekoporã"
    reference = [
        "Resolución MDS N° 433/2024, Manual Operativo del Programa Tekoporã, Anexo I, § 1.1.4 (máximos de participantes)",
        'https://biblioteca.mds.gov.py/bitstream/handle/123456789/2177/433-24-SE-ABROGA-LA-RES.-N%c2%b0-563-2016-Y-SE-APRUEBA-EL-MANUAL-OPERATIVO-DEL-PROGRAMA-TEKOPORA.pdf',
    ]
    definition_period = MONTH
    documentation = """
    Estructura del MDS: bono alimentario familiar + un monto por participante (niños/as y adolescentes, embarazada,
    adulto mayor sin pensión universal, discapacidad leve) + un monto por persona con discapacidad severa, dentro
    de los máximos de participantes del Manual Operativo (Res. MDS 433/2024) y de un tope por familia; las
    familias indígenas perciben un monto fijo.
    ADVERTENCIA: montos de prensa / página del MDS, tratados como mensuales (ver los parámetros).
    """

    def formula(familia, period, parameters):
        tk = parameters(period).beneficios_sociales.tekopora
        elegible = familia("tekopora_elegible", period)

        def contar(variable, maximo):
            return min_(familia.sum(familia.members(variable, period)), maximo)

        participantes = (
            contar("tekopora_participante_nino", tk.maximos.ninos)
            + contar("embarazada", tk.maximos.embarazada)
            + contar("tekopora_participante_adulto_mayor", tk.maximos.adulto_mayor)
            + contar("discapacidad_leve", tk.maximos.discapacidad_leve)
        )
        severos = contar("discapacidad_severa", tk.maximos.discapacidad_severa)

        composicion = (
            tk.montos.bono_alimentario
            + participantes * tk.montos.por_participante
            + severos * tk.montos.discapacidad_severa
        )
        monto = where(
            familia("familia_indigena", period),
            tk.montos.familia_indigena,
            min_(composicion, tk.montos.tope_familia),
        )
        return where(elegible, monto, 0)


class tekopora_elegible(Variable):
    value_type = bool
    entity = Familia
    label = "Elegibilidad para Tekoporã"
    definition_period = MONTH
    documentation = """
    Aproximación: ingreso per cápita bajo la línea de pobreza extrema (INE, rural) y al menos un participante
    posible (niño/a o adolescente, embarazada, persona con discapacidad). La focalización real usa el ICV.
    """

    def formula(familia, period, parameters):
        ingreso_per_capita = familia("ingreso_familiar_per_capita", period)
        linea = parameters(period).beneficios_sociales.tekopora.umbral_pobreza_extrema
        miembros = familia.members
        tiene_participante = familia.any(
            miembros("tekopora_participante_nino", period)
            + miembros("embarazada", period)
            + miembros("discapacidad_leve", period)
            + miembros("discapacidad_severa", period)
        )
        return (ingreso_per_capita < linea) & tiene_participante


class tekopora_participante_nino(Variable):
    value_type = bool
    entity = Persona
    label = "Niño/a o adolescente participante de Tekoporã (0-18 años, 18 incluido)"
    reference = [
        "Resolución MDS N° 433/2024, Anexo I, § 1.1.4 (p. 5): niños/as y adolescentes de 0 a 18 años",
        'https://biblioteca.mds.gov.py/bitstream/handle/123456789/2177/433-24-SE-ABROGA-LA-RES.-N%c2%b0-563-2016-Y-SE-APRUEBA-EL-MANUAL-OPERATIVO-DEL-PROGRAMA-TEKOPORA.pdf',
    ]
    definition_period = MONTH

    def formula(persona, period, parameters):
        # Manual Operativo (Res. MDS 433/2024), § 1.1.4 and § 4.1.5: "de 0 a 18 años", read as 18 included.
        edad_maxima = parameters(period).beneficios_sociales.tekopora.edad_maxima_nino
        return persona("edad", period) <= edad_maxima


class tekopora_participante_adulto_mayor(Variable):
    value_type = bool
    entity = Persona
    label = "Adulto mayor participante de Tekoporã (sin pensión universal)"
    definition_period = MONTH

    def formula(persona, period, parameters):
        edad_minima = parameters(
            period
        ).beneficios_sociales.adultos_mayores.pension_alimentaria.edad_minima
        return (persona("edad", period) >= edad_minima) & (
            persona("paam_monto", period) <= 0
        )


class embarazada(Variable):
    value_type = bool
    entity = Persona
    label = "Mujer embarazada"
    definition_period = MONTH


class discapacidad_leve(Variable):
    value_type = bool
    entity = Persona
    label = "Persona con discapacidad leve"
    definition_period = MONTH


class discapacidad_severa(Variable):
    value_type = bool
    entity = Persona
    label = "Persona con discapacidad severa"
    definition_period = MONTH


class familia_indigena(Variable):
    value_type = bool
    entity = Familia
    label = "Familia indígena"
    definition_period = MONTH


# Helper vars
class edad(Variable):
    value_type = int
    entity = Persona
    label = "Edad de la persona"
    definition_period = MONTH


class es_menor(Variable):
    value_type = bool
    entity = Persona
    definition_period = MONTH

    def formula(persona, period, parameters):
        return persona("edad", period) < 18


class ingreso_familiar_per_capita(Variable):
    value_type = float
    entity = Familia
    definition_period = MONTH

    def formula(familia, period, parameters):
        ingreso_total = familia.sum(
            familia.members("salario_bruto", period)
        )  # Simplified income
        tamano = familia.nb_persons()
        return ingreso_total / tamano
