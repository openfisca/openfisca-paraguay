from openfisca_core.model_api import *

from openfisca_paraguay.entities import Persona


class paam_monto(Variable):
    value_type = float
    entity = Persona
    label = "Monto de Pensión Alimentaria para Adultos Mayores"
    definition_period = MONTH

    def formula(persona, period, parameters):
        edad = persona("edad", period)
        min_edad = parameters(
            period
        ).beneficios_sociales.adultos_mayores.pension_alimentaria.edad_minima
        fraccion = parameters(
            period
        ).beneficios_sociales.adultos_mayores.pension_alimentaria.monto_fraccion_salario_minimo
        # Legal floor: one quarter of the monthly legal minimum wage in force
        # (Ley 6381/2020 art. 1; Decreto 3816/2020 art. 13; Ley 7322/2024 art. 3).
        monto = fraccion * parameters(period).laboral.salario_minimo.mensual

        # Condition: Age >= 65 and No Pension
        tiene_pension = persona("tiene_jubilacion", period)

        elegible = (edad >= min_edad) & (~tiene_pension)

        return where(elegible, monto, 0)


class tiene_jubilacion(Variable):
    value_type = bool
    entity = Persona
    label = "Indica si tiene jubilación contributiva"
    definition_period = MONTH
