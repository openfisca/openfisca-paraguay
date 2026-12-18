from openfisca_core.model_api import *

from openfisca_paraguay.entities import Persona


class idu_dividendos_monto(Variable):
    value_type = float
    entity = Persona
    label = "Impuesto a los Dividendos y a las Utilidades (IDU) retenido a un beneficiario residente"
    reference = "Ley N° 6380/2019, arts. 40-43"
    definition_period = YEAR

    def formula(persona, period, parameters):
        dividendos = persona("ingreso_dividendos", period, options=[ADD])
        tasa = parameters(period).impuestos.idu.tasa_residentes
        return dividendos * tasa
