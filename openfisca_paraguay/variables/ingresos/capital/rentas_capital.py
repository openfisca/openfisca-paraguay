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
    label = "Ingresos por intereses o rendimientos financieros gravados por el IRP-RGC"
    definition_period = MONTH
    documentation = """
    Intereses no exonerados por el art. 56 de la Ley 6380/2019. Los intereses de depósitos en bancos, financieras,
    cooperativas y mutuales (art. 56 num. 12) van en ingreso_intereses_depositos_exonerados.
    """


class ingreso_intereses_depositos_exonerados(Variable):
    value_type = float
    entity = Persona
    label = "Intereses, comisiones o rendimientos de depósitos en entidades bancarias, financieras, cooperativas y mutuales (exonerados)"
    reference = "Ley N° 6380/2019, art. 56 num. 12 (Gaceta Oficial N° 186, 25-09-2019, p. 27)"
    definition_period = MONTH
    documentation = """
    Art. 56 num. 12: exonerados del IRP "los intereses, comisiones o rendimientos por depósitos o colocaciones de
    capitales en entidades bancarias y financieras en el país, regidas por la Ley N° 861/1996, así como en Cooperativas
    y Mutuales que realicen actividades de Ahorro y Crédito". Variable de entrada; no entra en la base del IRP-RGC.
    """
