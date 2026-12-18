from openfisca_core.model_api import *

from openfisca_paraguay.entities import Persona


class ingreso_dividendos(Variable):
    value_type = float
    entity = Persona
    label = "Dividendos y utilidades de entidades sujetas al IDU"
    reference = "Ley N° 6380/2019, arts. 40-43"
    definition_period = MONTH


class ingreso_dividendos_no_idu(Variable):
    value_type = float
    entity = Persona
    label = "Utilidades no sujetas al IDU (sociedades simples, cooperativas, mutuales)"
    reference = [
        "Ley N° 6380/2019, arts. 40 y 57",
        "Decreto N° 3184/2019, Anexo, art. 2",
    ]
    definition_period = MONTH


class ingreso_alquileres(Variable):
    value_type = float
    entity = Persona
    label = "Ingresos por alquiler de inmuebles"
    definition_period = MONTH


class gastos_alquileres_documentados(Variable):
    value_type = float
    entity = Persona
    label = "Impuesto inmobiliario, mantenimiento y administración documentados de los inmuebles alquilados"
    reference = "Ley N° 6380/2019, art. 59"
    definition_period = MONTH


class ingreso_intereses(Variable):
    value_type = float
    entity = Persona
    label = "Ingresos por intereses o rendimientos financieros"
    definition_period = MONTH
