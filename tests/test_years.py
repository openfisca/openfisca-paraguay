"""Every variable with a formula computes for every survey or typical-case year.

Template from the socle (public-policy-guides/core, docs/conventions/tests-modeles.md, gabarits/test_years.py),
after openfisca-senegal 0.29.17. Depends on openfisca-core only.

Why: a parameter that starts or dies out at a date breaks every formula that is not split by regime;
a single typical-case year never sees it.
"""

import pytest

from openfisca_core.simulation_builder import SimulationBuilder

from openfisca_paraguay import CountryTaxBenefitSystem

# 1. Survey and typical-case years: EPHC annual 2022-2025 (data pipeline), typical cases 2025
#    (Public Policy Lab), 2026 (guide).
YEARS = ["2022", "2023", "2024", "2025", "2026"]

# 2. Variables whose input comes from another package: none.
OUTSIDE_MODEL: set[str] = set()

# Known gaps (debt, see the model backlog): parameters whose series starts after a survey year,
# so the formula cannot compute before that date. {variable: first year it computes}. The test
# fails if a gap disappears (remove it here) or if a new variable fails.
KNOWN_GAPS = {
    # Hambre Cero daily value (15 000 G.): series starts 2025-01-01 and has no source (Ley 7264/2024, published
    # 2024-04-05, creates the FONAE; its text and the decree fixing a daily value were not read; whether the
    # programme paid anything before 2025 is not established). Needs the Ley 7264 article on the amount.
    "hambre_cero_valor_mensual": "2025",
    # Employer rate 16.5 % dated 2024-01-01 (conventional date). Ley 98/1992 (14 %, 1992-12-31) is read, but the
    # 2.5 % additional contribution before Ley 7446/2024 (Gaceta 269, 2024-12-30) has no text establishing its
    # legal basis or rate in 2022-2023 (components SNPP 1 %, MSPyBS 1 %, paludismo 0.5 % expired 1979: unresolved).
    "ips_aporte_empleador": "2024",
    # Tekoporã: model values (base 450 000, health 150 000, education 100 000, cap 1 700 000; poverty line 293 000)
    # carry no source and contradict the MDS page (112 500 / 50 000 per participant, 2026). No text fixing amounts
    # was found (Res. MDS 433/2024 gives none; Tekoporã Mbarete 2023 raise: text unknown).
    "tekopora_bono_educacion_individual": "2025",
    "tekopora_bono_salud_individual": "2025",
    "tekopora_elegible": "2024",
    "tekopora_monto_total": "2025",
}

# 3. No net-to-gross inversion in the model: one mode.
MODES = {"direct": {}}

# 4. Gross monthly income of the first person; person cases that change the schedule.
INCOMES = {"direct": {"salario_bruto": 8e6}}
PERSON_CASES = {"employee": {}, "older_person": {"edad": 70, "salario_bruto": 0}}


def _situation(mode: str, year: str, case: dict) -> dict:
    """Two-person family and household."""
    month = f"{year}-01"
    values = {**INCOMES[mode], **case}
    person = {name: {month: value} for name, value in values.items()}
    return {
        "personas": {"a": person, "b": {}},
        "familias": {"f": {"jefes": ["a"], "miembros": ["b"]}},
        "hogares": {"h": {"jefes": ["a"], "miembros": ["b"]}},
    }


@pytest.mark.parametrize("case", sorted(PERSON_CASES))
@pytest.mark.parametrize("year", YEARS)
@pytest.mark.parametrize("mode", sorted(MODES))
def test_every_formula_computes(mode, year, case):
    """Every formula computes, except the documented gaps."""
    tbs = CountryTaxBenefitSystem(**MODES[mode])
    simulation = SimulationBuilder().build_from_entities(
        tbs, _situation(mode, year, PERSON_CASES[case])
    )
    errors = {}
    for name, variable in sorted(tbs.variables.items()):
        if not variable.formulas or name in OUTSIDE_MODEL:
            continue
        period = (
            year
            if variable.definition_period in ("year", "eternity")
            else f"{year}-01"
        )
        try:
            simulation.calculate(name, period)
        except Exception as error:  # noqa: BLE001 - every failure is reported
            errors[name] = f"{type(error).__name__}: {error}"[:200]
    expected = {name for name, first in KNOWN_GAPS.items() if year < first}
    unexpected = {name: error for name, error in errors.items() if name not in expected}
    closed = expected - set(errors)
    assert not unexpected, unexpected
    assert not closed, f"gaps closed in {year}, update KNOWN_GAPS: {sorted(closed)}"
