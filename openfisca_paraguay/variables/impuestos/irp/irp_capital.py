from openfisca_core.model_api import *

from openfisca_paraguay.entities import Persona


class irp_capital_alquileres_renta_neta(Variable):
    value_type = float
    entity = Persona
    label = "Renta neta de los alquileres (IRP-RGC)"
    reference = "Ley N° 6380/2019, art. 59"
    definition_period = YEAR

    def formula(persona, period, parameters):
        alquileres = persona("ingreso_alquileres", period, options=[ADD])
        gastos = persona("gastos_alquileres_documentados", period, options=[ADD])
        fraccion = parameters(period).impuestos.irp.rentas_capital.alquileres_renta_neta_presunta
        # The taxpayer chooses between the presumed base and the rent net of documented costs.
        return max_(min_(alquileres * fraccion, alquileres - gastos), 0)


class irp_capital_ingreso_gravado(Variable):
    value_type = float
    entity = Persona
    label = "Renta neta gravada por el IRP-RGC"
    reference = "Ley N° 6380/2019, arts. 57 y 59"
    definition_period = YEAR

    def formula(persona, period, parameters):
        # Dividends of entities subject to the IDU are taxed by the IDU (arts. 40-43), not here:
        # for a resident natural person the IDU is a single and final payment (art. 41, last paragraph).
        dividendos_no_idu = persona("ingreso_dividendos_no_idu", period, options=[ADD])
        alquileres = persona("irp_capital_alquileres_renta_neta", period)
        # Interest and dividends not subject to the IDU are taxed on their full amount (art. 59).
        # Interest exempt under art. 56 (num. 12: bank, finance company, cooperative and mutual deposits) is input
        # separately (ingreso_intereses_depositos_exonerados) and not added here.
        intereses = persona("ingreso_intereses", period, options=[ADD])
        return dividendos_no_idu + alquileres + intereses


class irp_capital_base_imponible(Variable):
    value_type = float
    entity = Persona
    label = "Base imponible del IRP-RGC"
    reference = [
        "Ley N° 6380/2019, arts. 57 y 59 (renta neta de las rentas y ganancias del capital)",
        "https://www.bacn.gov.py/leyes-paraguayas/9332/ley-n-6380-de-modernizacion-y-simplificacion-del-sistema-tributario-nacional",
    ]
    definition_period = YEAR

    def formula(persona, period, parameters):
        return persona("irp_capital_ingreso_gravado", period)


class irp_capital_monto(Variable):
    value_type = float
    entity = Persona
    label = "Monto del Impuesto a la Renta Personal - Capital"
    reference = "Ley N° 6380/2019, art. 60"
    definition_period = YEAR

    def formula(persona, period, parameters):
        base = persona("irp_capital_base_imponible", period)
        tasa = parameters(period).impuestos.irp.rentas_capital.tasa
        return base * tasa
