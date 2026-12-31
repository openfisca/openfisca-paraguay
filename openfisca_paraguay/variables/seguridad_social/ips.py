from openfisca_core.model_api import *

from openfisca_paraguay.entities import Persona


class ips_aporte_empleado(Variable):
    value_type = float
    entity = Persona
    label = "Aporte del empleado al IPS"
    reference = [
        "Ley N° 98/1992, art. 2 (art. 17 a) del Decreto-Ley N° 1860/1950): aporte obrero 9 %",
        'https://www.bacn.gov.py/leyes-paraguayas/4394/ley-n-98',
    ]
    definition_period = MONTH

    def formula(persona, period, parameters):
        base = persona("salario_imponible_ips", period)
        tasa = parameters(period).seguridad_social.ips.tasa_empleado_general
        return base * tasa


class ips_aporte_empleador(Variable):
    value_type = float
    entity = Persona
    label = "Aporte del empleador al IPS (14 % y, desde 2020, el adicional del 2,5 %)"
    reference = [
        "Ley N° 98/1992, art. 2 (art. 17 b) del Decreto-Ley N° 1860/1950): aporte patronal 14 %",
        'https://www.bacn.gov.py/leyes-paraguayas/4394/ley-n-98',
        "Ley N° 7446/2024, arts. 7 y 9: aporte adicional del 2,5 %",
        'https://www.gacetaoficial.gov.py/index/getDocumento/90196',
    ]
    definition_period = MONTH

    def formula_1992_12_31(persona, period, parameters):
        base = persona("salario_imponible_ips", period)
        ips = parameters(period).seguridad_social.ips
        return base * ips.tasa_empleador

    def formula_2020_01_01(persona, period, parameters):
        base = persona("salario_imponible_ips", period)
        ips = parameters(period).seguridad_social.ips
        return base * (ips.tasa_empleador + ips.tasa_empleador_adicional)
