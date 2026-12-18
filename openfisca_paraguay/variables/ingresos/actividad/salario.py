from openfisca_core.model_api import *

from openfisca_paraguay.entities import Persona


class salario_bruto(Variable):
    value_type = float
    entity = Persona
    label = "Salario bruto mensual"
    definition_period = MONTH


class salario_imponible_ips(Variable):
    value_type = float
    entity = Persona
    label = "Salario base para el cálculo de aportes al IPS"
    reference = "Ley N° 98/1992, art. 2 (art. 17 a) y b) del Decreto-Ley N° 1860/1950)"
    definition_period = MONTH

    def formula(persona, period, parameters):
        # The contribution is assessed on the wage paid; no text read sets a ceiling on the base.
        return persona("salario_bruto", period)
