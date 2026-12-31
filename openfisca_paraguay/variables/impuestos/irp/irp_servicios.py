from openfisca_core.model_api import *

from openfisca_paraguay.entities import Persona


class irp_servicios_ingreso_bruto_anual(Variable):
    value_type = float
    entity = Persona
    label = "Renta bruta anual IRP-RSP (ingresos brutos menos aportes del trabajador al IPS)"
    reference = [
        "Ley N° 6380/2019, art. 63 (renta bruta; se excluyen los aportes del trabajador)",
        "https://www.bacn.gov.py/leyes-paraguayas/9332/ley-n-6380-de-modernizacion-y-simplificacion-del-sistema-tributario-nacional",
    ]
    definition_period = YEAR

    def formula(persona, period, parameters):
        # Renta bruta (Ley 6380/2019, art. 63 al. 2): the worker's contributions to the
        # pension / social security scheme are excluded from the renta bruta.
        # Le seuil MNA (art. 62) se teste sur cette renta bruta.
        salario = persona("salario_bruto", period, options=[ADD])
        independiente = persona("ingreso_laboral_independiente", period, options=[ADD])
        ips = persona("ips_aporte_empleado", period, options=[ADD])
        return salario + independiente - ips


class irp_servicios_gastos_deducibles(Variable):
    value_type = float
    entity = Persona
    label = "Gastos deducibles para IRP-RSP"
    reference = [
        "Ley N° 6380/2019, arts. 64-68 (renta neta, egresos deducibles y no deducibles)",
        "https://www.bacn.gov.py/leyes-paraguayas/9332/ley-n-6380-de-modernizacion-y-simplificacion-del-sistema-tributario-nacional",
    ]
    definition_period = YEAR

    def formula(persona, period, parameters):
        # Art. 64 num. 5 only covers the employer contribution (not modelled: it is not
        # in the employee's income); the worker's contribution is excluded upstream (art. 63).
        return persona("irp_servicios_otros_gastos_deducibles", period)


class irp_servicios_otros_gastos_deducibles(Variable):
    value_type = float
    entity = Persona
    label = "Otros gastos deducibles documentados (Salud, educación, etc.)"
    definition_period = YEAR


class irp_servicios_base_imponible(Variable):
    value_type = float
    entity = Persona
    label = "Renta Neta Imponible IRP-RSP"
    reference = [
        "Ley N° 6380/2019, art. 64 (renta neta)",
        "https://www.bacn.gov.py/leyes-paraguayas/9332/ley-n-6380-de-modernizacion-y-simplificacion-del-sistema-tributario-nacional",
    ]
    definition_period = YEAR

    def formula(persona, period, parameters):
        ingreso = persona("irp_servicios_ingreso_bruto_anual", period)
        gastos = persona("irp_servicios_gastos_deducibles", period)
        mna = parameters(period).impuestos.irp.rentas_servicios.mna

        # Check if threshold is met
        # Usually checking threshold is for BECOMING a taxpayer, but here we calculate tax if liable
        # Simplified: if income > MNA, then tax is calculated on Net Income (Income - Expenses)
        # Note: The legislation says "Taxpayers who exceed... will settle tax on total gross income minus deductible expenses"

        es_contribuyente = ingreso > mna

        renta_neta = max_(0, ingreso - gastos)
        return where(es_contribuyente, renta_neta, 0)


class irp_servicios_monto(Variable):
    value_type = float
    entity = Persona
    label = "Monto del Impuesto a la Renta Personal - Servicios"
    reference = [
        "Ley N° 6380/2019, art. 69 (tasas progresivas)",
        "https://www.bacn.gov.py/leyes-paraguayas/9332/ley-n-6380-de-modernizacion-y-simplificacion-del-sistema-tributario-nacional",
    ]
    definition_period = YEAR

    def formula(persona, period, parameters):
        base = persona("irp_servicios_base_imponible", period)
        bareme = parameters(period).impuestos.irp.rentas_servicios.bareme

        return bareme.calc(base)
