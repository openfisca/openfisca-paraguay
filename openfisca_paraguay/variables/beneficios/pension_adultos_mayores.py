from openfisca_core.model_api import *

from openfisca_paraguay.entities import Persona


class paam_monto(Variable):
    value_type = float
    entity = Persona
    label = "Monto de Pensión Alimentaria para Adultos Mayores"
    definition_period = MONTH
    reference = [
        "Ley N° 6381/2020, art. 2 (nuevos arts. 1 y 3 de la Ley N° 3728/2009)",
        "Ley N° 7322/2024, arts. 3 y 12",
    ]
    documentation = """
    Derecho legal, no la cobertura efectiva (la incorporación es gradual según el presupuesto, Ley 7322 art. 6).
    Edad: 65 años; desde la Ley 7322/2024 (art. 3), 60 con discapacidad severa y 55 en comunidades indígenas.
    Exclusiones (Ley 6381/2020 nuevo art. 3; Ley 7322/2024 art. 12): sueldo (y asegurado cotizante del IPS),
    jubilación o pensión, contribuyente del impuesto a la renta (IRP en cualquiera de sus modalidades).
    No modelado: más de 30 cabezas de ganado; ingresos declarados al IVA (Ley 6381); "situación de
    vulnerabilidad social" (Ley 6381 art. 1), sin criterio operativo en la ley.
    """

    def formula(persona, period, parameters):
        pam = parameters(period).beneficios_sociales.adultos_mayores.pension_alimentaria
        edad = persona("edad", period)
        edad_minima = where(
            persona.familia("familia_indigena", period),
            pam.edad_minima_indigena,
            where(
                persona("discapacidad_severa", period),
                pam.edad_minima_discapacidad_severa,
                pam.edad_minima,
            ),
        )
        # Legal floor: one quarter of the monthly legal minimum wage in force
        # (Ley 6381/2020 art. 1; Decreto 3816/2020 art. 13; Ley 7322/2024 art. 3).
        monto = pam.monto_fraccion_salario_minimo * parameters(period).laboral.salario_minimo.mensual
        anio = period.this_year
        excluido = (
            persona("tiene_jubilacion", period)
            + (persona("salario_bruto", period) > 0)
            + (persona("irp_servicios_monto", anio) > 0)
            + (persona("irp_capital_monto", anio) > 0)
        )
        elegible = (edad >= edad_minima) * not_(excluido)
        return where(elegible, monto, 0)


class tiene_jubilacion(Variable):
    value_type = bool
    entity = Persona
    label = "Indica si tiene jubilación contributiva"
    definition_period = MONTH
