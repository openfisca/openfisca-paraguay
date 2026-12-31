# Changelog

### 0.8.9 - [#35](https://github.com/openfisca/openfisca-paraguay/pull/35)

* Minor change. Updated references only. All amounts, dates and formulas are unchanged.
* Link the July 2024 minimum wage and daily rate to Decreto N° 1909/2024, arts. 1–2, published by the Presidency.
* Link the Tekoporã participant limits to the MDS library record for Resolución N° 433/2024 and correct the section on ages to § 1.1.5 (p. 6).
* Cite the historical Tekoporã amounts in Resolución SAS N° 563/2016 and the 25% increase in the 2023 MDS report. Keep the monthly assumption explicit.

### 0.8.8

* Documentation only (no value or formula changes).
* Details (audit MOD-14, issue #2, "cite the source in the Python code"): `reference` added to 9 computed variables: `ips_aporte_empleado`, `ips_aporte_empleador` (Ley N° 98/1992 art. 2; Ley N° 7446/2024 arts. 7 and 9), `irp_servicios_ingreso_bruto_anual` (Ley N° 6380/2019 art. 63), `irp_servicios_gastos_deducibles` (arts. 64-68), `irp_servicios_base_imponible` (art. 64), `irp_servicios_monto` (art. 69), `irp_capital_base_imponible` (arts. 57 and 59), `tekopora_monto_total`, `tekopora_participante_nino` (Res. MDS N° 433/2024, Anexo I, § 1.1.4). Articles of Ley 6380 read on the BACN copy kept in the sources repository (2026-12-31). Left without reference: `es_menor`, `ingreso_familiar_per_capita`, `tekopora_elegible`, `tekopora_participante_adulto_mayor` (modelling approximations, no text states them).

### 0.8.7

* Documentation only (no value or formula changes).
* Details (audit MOD-14, lot B): `impuestos.irp.rentas_servicios.bareme` and `mna` cite Decreto N° 2787/2019, art. 1 no. 4, on the Gaceta Oficial (No. 214, 04-11-2019, p. 38, read 2026-12-29) instead of the unofficial impuestospy.com copy; start date 2020-01-01 confirmed.

### 0.8.6

* Tax and benefit system evolution (no API change: one parameter and one input variable added, none removed).
* Periods concerned: 2020-01-01 onwards.
* Details (audit MOD-14, issue #2, reports of the formulas part):
  - Tekoporã: children and adolescents participate up to 18 years included (Res. MDS 433/2024, Manual Operativo, § 1.1.4 "de 0 a 18 años", § 4.1.5 "adolescentes de 15 a 18 años"); new parameter `beneficios_sociales.tekopora.edad_maxima_nino` (18). `tekopora_participante_nino` and `tekopora_elegible` used `edad < 18` before. `es_menor` is unchanged.
  - IRP-RGC: new input variable `ingreso_intereses_depositos_exonerados` (Ley 6380/2019, art. 56 num. 12: interest on deposits in banks, finance companies, cooperatives and mutuals), not added to the taxed income. `ingreso_intereses` keeps the taxed interest; data pipelines that put all interest there are unchanged.

### 0.8.5

* Documentation only (no value or formula changes).
* Details: `impuestos.irp.rentas_servicios.mna` cites Decreto N° 3184/2019, Anexo, arts. 60 and 64 (Gaceta Oficial N° 253, pp. 403-404): G. 80,000,000 of "ingresos gravados" from personal services. The decree is silent on the worker's pension contributions; the threshold stays tested on the renta bruta of Ley 6380, art. 63 (contributions excluded).

### 0.8.4

* Tax and benefit system evolution (no API change: two parameters added, none removed).
* Periods concerned: 2020-07-02 onwards (exclusions), 2024-10-28 onwards (ages).
* Details (audit MOD-14, issue #2, part 2: formulas read against the primary texts):
  - `paam_monto`: exclusions of Ley N° 6381/2020 (new art. 3 of Ley N° 3728/2009) and Ley N° 7322/2024 (art. 12) applied: a person with a wage (insured contributor to the IPS), a retirement pension (`tiene_jubilacion`) or liable to the IRP in the year (`irp_servicios_monto` or `irp_capital_monto` > 0) gets nothing. Before, only `tiene_jubilacion` excluded.
  - `paam_monto`: ages of Ley N° 7322/2024, art. 3: 60 for persons with a certified severe disability, 55 in Indigenous communities (`familia_indigena`); new parameters `edad_minima_discapacidad_severa` and `edad_minima_indigena` (65 from 2020-07-02, Ley N° 6381/2020).
  - Not modelled (documented): cattle above 30 head, VAT-declared income (Ley 6381), "vulnerabilidad social".
  - Downstream: Tekoporã counts an older adult as a participant when `paam_monto` is 0, so salaried older adults of poor families now count.

### 0.8.3

* Tests and documentation only (no value or formula changes).
* Details (audit MOD-14, issue #2):
  - Batch D: the 2020-01-01 start date of the VAT rates is confirmed by Decreto N° 3107/2019, art. 4 (unofficial relay; Gazette issue not identified); documentation of `impuestos.iva.tasa_general` and `tasa_reducida` updated.
  - Batch E (typical cases): `tests/cas_types/test_cas_types_guia.yaml`, 5 hand-computed cases drawn from the Paraguay guide: minimum-wage worker (IPS, month; IRP, year 2026 with the July uprating), self-employed worker in the top IRP bracket, Tekoporã families (cap of 4 children; severe disability). VAT has no formula (`iva_consumo_estimado` is an input), so no VAT case.

### 0.8.2

* Metadata change (references and documentation only; no value or formula changes).
* Details (audit MOD-14, issue #2, batch C: parameters not yet checked by the Paraguay guide):
  - Checked against the primary text in the guide's corpus: Tekoporã `maximos.*` (5; Res. MDS N° 433/2024, Anexo I, § 1.1.4, now linked to the PDF instead of the library home page), `umbral_pobreza_extrema` (INE 2025, cuadro N° 1), IDU `tasa_residentes` (Ley N° 6380/2019, art. 43), IRP `alquileres_renta_neta_presunta` (art. 59, num. 2 a)).
  - Not changed, normative text still missing: Tekoporã `montos.tope_familia`, Hambre Cero `valor_diario` and `dias_clase_anuales` (see their documentation).

### 0.8.1

* Metadata change (references only; no value or formula changes).
* Details (audit MOD-14, issue #2, first batch):
  - Minimum wage (`laboral.salario_minimo.mensual`, `.diario`): links to the Gaceta Oficial for every decree from 2016 to 2026 (2024: Resolución MTESS N° 507/2024, copy of the Asociación Rural del Paraguay, the decree's Gazette text not being identified); the 2017-07-01 reference is now Decreto N° 7351/2017, art. 1 (Gaceta Oficial N° 124, 03-07-2017), instead of the MTESS history sheet.
  - Pension for older persons: links for Decreto N° 3816/2020 (Gaceta) and Ley N° 7322/2024 (BACN).
  - VAT: Ley N° 2421/2004 linked to the BACN instead of Justia.

### 0.8.0

* Tax and benefit system evolution. Breaking: removes the parameter `seguridad_social.ips.tasa_empleador_general` (16.5 %).
* Periods concerned: 1992-12-31 onwards.
* Details:
  - The employer IPS contribution is split in two parameters (author's decision Q241 a, 28-12-2026): `seguridad_social.ips.tasa_empleador` 14 % from 1992-12-31 (Ley N° 98/1992, art. 2) and `seguridad_social.ips.tasa_empleador_adicional` 2.5 % from 2020-01-01 (same references and dating as the former 16.5 %: MSPyBS 1 %, paludismo 0.5 %, SNPP 1 %; Ley N° 7446/2024).
  - `ips_aporte_empleador` sums the two: unchanged from 2020 (16.5 %); 14 % from 1992-12-31 to 2019 (before, the parameter was undefined).
  - Downstream: the Paraguay lab showed `tasa_empleador_general` in its IPS section; it must show the two new parameters.

### 0.7.0

* Tax and benefit system evolution.
* Periods concerned: 2024-04-01 onwards.
* Details:
  - `hambre_cero_valor_mensual`: monthly average of 180 school days (daily value x `dias_clase_anuales` / 12 = 270 000 G) instead of 20 days every month (360 000 G), and non-zero from April 2024 (Ley 7264/2024, Gaceta Oficial 05-04-2024; Decreto 1584/2024) instead of 2025. Author's decision of 26-12-2026 (option B, applied as option A: see below).
  - New parameter `beneficios_sociales.escolar.hambre_cero.dias_clase_anuales`: 180 from 2024-04-01 (Decreto 1584/2024 art. 5: every day of the school year; 180 days of the school calendar cited by the MDS, "Hambre Cero en las Escuelas — Informaciones generales", 2025). 0 before (programme did not exist).
  - `valor_diario`: 18 000 G from 2024-04-01 instead of 2025-01-01 (same provisional source: MDS statement in the press about 2024 contract prices); the 2022 reference no longer cites the 2024 law as if it were dated 2022.
  - Population still approximated by age 5-18: Decreto 1584/2024 art. 4 serves ENROLLED pupils (early, basic and secondary education, public or subsidised private schools), but the quarterly EPHC used by openfisca-paraguay-data has no education module (ED08 attendance, ED09 sector). To be replaced by enrolment when the data contain it.
  - New YAML tests `tests/hambre_cero/`.

### 0.6.1

* Technical improvement. Removes two unused parameters without a source: `beneficios_sociales.discapacidad.pension.monto` (869 700 from 2025) and `laboral.salario_minimo.hora` (12 080 from 2025-07-01); no variable and no known downstream package used them.
* Details:
  - `index.yaml` titles for the 18 parameter folders (explorer rule, `ppg-explorer audit`).
  - `tekopora.umbral_pobreza_extrema`: a dated reference for each value (2022-2025).
  - `ppg-explorer audit`: 18/18 folders titled, 25/25 parameters with dated references.

### 0.6.0

* Tax and benefit system evolution. Breaking: removes the variables `tekopora_bono_salud_individual` and `tekopora_bono_educacion_individual` and the parameters `tekopora.monto_base`, `bono_salud`, `bono_educacion`, `bono_adulto_mayor`, `bono_discapacidad`, `limite_hogar` (no known downstream use; `tekopora_monto_total` and `tekopora_elegible` keep their names).
* Periods concerned: 2020-01-01 onwards.
* Details:
  - Tekoporã rebuilt on the MDS structure: family food bonus + amount per participant (children 0-17 up to 4, pregnant woman, older adult without the universal pension, mild disability, 1 each) + amount per person with severe disability (up to 2), within a family ceiling; indigenous families receive a fixed amount. Maximum participants from the operating manual (Res. MDS 433/2024). Amounts: 2020 (CEPAL) 90 000 / 40 000 / 150 000 / 225 000, ceiling 430 000; from 2023-09-01 (Tekoporã Mbarete, +25 %) 112 500 / 50 000 / 187 500 / 281 250, ceiling 537 500. WARNING: press / MDS page values, no normative text; treated as MONTHLY (maintainer's decision); the press says payments were bimonthly before 2023, so pre-2023-09 amounts may be per two months.
  - New input variables: `embarazada`, `discapacidad_leve`, `discapacidad_severa` (Persona), `familia_indigena` (Familia).
  - Eligibility threshold `tekopora.umbral_pobreza_extrema`: INE rural extreme poverty line 2022-2025 (308 878 to 376 816) instead of the unsourced 293 000 from 2024.
  - `KNOWN_GAPS` is now empty.
  - `beneficios_sociales.escolar.hambre_cero.valor_diario`: 18 000 G from 2025-01-01 instead of the unsourced 15 000 G. Source: statement of the MDS vice-minister reported by the press (Última Hora, 02-11-2026: average cost about USD 3, i.e. G 18 000, per pupil; 2024 contract prices still in force). Provisional, flagged as press / MDS statement, Ley 7264/2024 (Gaceta Oficial N° 66) read: it sets no per-pupil amount (art. 10 delegates technical regulations to the MDS); Decreto 1584/2024 still to be read.

### 0.5.6

* Tax and benefit system evolution.
* Periods concerned: 2020-01-01 onwards.
* Details:
  - `seguridad_social.ips.tasa_empleador_general`: 16.5 % dated 2020-01-01 instead of the conventional 2024-01-01; references for each component of the additional 2.5 % (MSPyBS 1 %: Ley 446/1957, Ley 1429/1999; paludismo 0.5 %: Ley 432/1973, extended, Ley 6469/2019 art. 76; SNPP 1 %: Ley 1265/1987, Ley 1652/2000).
  - `beneficios_sociales.escolar.hambre_cero.valor_diario`: 0 from 2022-01-01 (programme created by Ley 7264/2024); the 15 000 G from 2025 is documented as unsourced.
  - `ips_aporte_empleador` and `hambre_cero_valor_mensual` removed from `KNOWN_GAPS`.

### 0.5.5

* Tax and benefit system evolution. Removes the parameter `pension_alimentaria.monto` (no known downstream use; `paam_monto` unchanged as a variable).
* Periods concerned: 2020-07-02 onwards.
* Areas concerned: `parameters/beneficios_sociales/adultos_mayores/pension_alimentaria`, `variables/beneficios/pension_adultos_mayores.py`.
* Details:
  - `edad_minima`: 65 years from 2020-07-02 (Ley N° 6381/2020, new art. 1 and art. 9 of Ley 3728/2009; Gaceta Oficial N° 10, 15-01-2020).
  - New `monto_fraccion_salario_minimo` (25 %, from 2020-07-02: Ley 6381/2020, Decreto 3816/2020 art. 13; 2024-10-28: Ley 7322/2024 art. 3); replaces `monto` (724 762 from 2025-01-01, unsourced). `paam_monto` = 25 % of the monthly legal minimum wage in force.
  - `paam_monto` removed from `KNOWN_GAPS`; other gaps documented precisely.

### 0.5.4

* Technical improvement.
* Details:
  - Add `tests/test_years.py` (socle template, public-policy-guides/core `docs/conventions/tests-modeles.md`): every
    variable with a formula computes for each survey and typical-case year (2022-2026), run by `make test`.
  - Known gaps listed in `KNOWN_GAPS` (series starting after 2022): `hambre_cero_valor_mensual`, `ips_aporte_empleador`,
    `paam_monto`, Tekoporã variables. The test fails if a new variable fails or if a gap closes.

### 0.5.3

* Tax and benefit system evolution (history and references, no change of current values except the 2026 minimum wage).
* Periods concerned: 1992-12-31 onwards.
* Areas concerned: `parameters/laboral/salario_minimo`, `parameters/impuestos/iva`, `parameters/seguridad_social/ips`, `parameters/beneficios_sociales/adultos_mayores`.
* Details (agreement with the « repères » guide, SOC-10):
  - `laboral.salario_minimo.mensual` and `.diario`: history 2016-12-01 to 2026-07-01 (no change in 2020), with the decree of each step (Decretos 6414/2016 … 6225/2026); 2026-07-01: 3 044 000 / 117 077.
  - `impuestos.iva.tasa_general` and `.tasa_reducida`: 2004-07-05 step (Ley N° 2421/2004, art. 6).
  - `seguridad_social.ips.tasa_empleado_general`: start date 1992-12-31 (Ley N° 98/1992) instead of the conventional 2024-01-01.
  - `impuestos.irp.rentas_servicios.bareme` and `.mna`: Decreto N° 2787/2019 (art. 1 no. 4, start date 2020-01-01) added to the references.
  - `beneficios_sociales.adultos_mayores.pension_alimentaria.edad_minima`: start date 2024-10-28 (Ley N° 7322/2024, arts. 3 and 6) and reference.

### 0.5.2

* Metadata change.
* Details:
  - `seguridad_social.ips.tasa_empleador_general`: link to the Ley N° 7446/2024 in the Gaceta Oficial (N° 269).
  - `irp_capital`: comment cites Ley N° 6380/2019, art. 41 (IDU is a single and final payment for a resident natural person), checked on the BACN.

### 0.5.1

* Technical improvement.
* Details:
  - Code comments and test names of the IRP-RSP renta bruta change (0.3.0) translated into English.

### 0.5.0

* Tax and benefit system evolution (breaking: parameter removed).
* Periods concerned: all.
* Areas concerned: `variables/ingresos/actividad/salario.py`, `parameters/seguridad_social/ips`.
* Details:
  - `salario_imponible_ips` is the gross wage, without a ceiling. The contribution is assessed on the wage paid (Ley 98/1992, art. 2, art. 17 a) and b)); no text read sets a ceiling of 12 minimum wages, and the parameter carried no reference.
  - Remove `seguridad_social.ips.tope_imponible_cantidad_salarios_minimos`. The formula also no longer depends on `laboral.salario_minimo.mensual`.

### 0.4.0

* Tax and benefit system evolution.
* Periods concerned: since 2020-01-01.
* Areas concerned: `variables/impuestos/irp/irp_capital.py`, `variables/impuestos/idu.py`, `variables/ingresos/capital`, `parameters/impuestos`.
* Details:
  - Company dividends leave the IRP-RGC: they are taxed by the new `idu_dividendos_monto` (IDU, 8 % for a resident beneficiary, Ley 6380/2019, arts. 40-43; parameter `impuestos.idu.tasa_residentes`).
  - New input `ingreso_dividendos_no_idu` (profits of simple partnerships, cooperatives and mutuals, art. 40 and Decreto 3184/2019, Anexo art. 2), taxed in full by the IRP-RGC.
  - Rents: the IRP-RGC base is the lower of 50 % of the rent (parameter `impuestos.irp.rentas_capital.alquileres_renta_neta_presunta`) and the rent net of the new input `gastos_alquileres_documentados` (art. 59), in the new variable `irp_capital_alquileres_renta_neta`.
  - Tests in `tests/irp/test_irp_capital_art59.yaml`; `irp_capital_ingreso_gravado` test updated.

### 0.3.1

* Parameters (metadata only, no value change).
* Details:
  - Fix the BACN URL of Ley 6380/2019 in `rentas_servicios/mna.yaml` (`/9580/` → `/9332/`).
  - Cite the articles: MNA = arts. 62 and 69, scale = art. 69, IRP-RGC rate = art. 60, IVA rates = art. 90; add references to `rentas_capital/tasa.yaml` and `iva/tasa_*.yaml`.

### 0.3.0

* Tax and benefit system evolution (breaking: IRP-RSP base).
* Periods concerned: all.
* Areas concerned: `variables/impuestos/irp/irp_servicios.py`.
* Details:
  - `irp_servicios_ingreso_bruto_anual` is now the *renta bruta*: the employee's IPS contribution (`ips_aporte_empleado`) is excluded from it (Ley 6380/2019, art. 63 al. 2). The MNA threshold of art. 62 (G. 80 000 000) is therefore tested on gross income net of IPS.
  - `irp_servicios_gastos_deducibles` no longer includes `ips_aporte_empleado`: art. 64 num. 5 only covers the employer contribution (not coded, it is not in the employee's income) and independent workers' contributions to a private scheme.
  - Tests: G. 8 000 000/month with G. 40 M of expenses gives IRP G. 3 788 800; G. 7 500 000/month (renta bruta 81.9 M) is liable; G. 7 000 000/month (renta bruta 76.44 M) is not.

### 0.2.4

* Tax and benefit system evolution.
* Periods concerned: since 2025-01-01.
* Areas concerned: `parameters/seguridad_social/ips`.
* Details:
  - `seguridad_social.ips.tasa_empleado_general`: 9 % unchanged in 2025 (the 9.5 % step is removed). Source: Ley N° 98/1992, art. 2 (art. 17 a) of Decreto-Ley N° 1860/1950). Ley N° 7446/2024 does not change the employee contribution.
  - `seguridad_social.ips.tasa_empleador_general`: 16.5 % unchanged in 2025 (the 17 % step is removed): 14 % (Ley 98/1992) plus the additional 2.5 %, which Ley N° 7446/2024 reallocates to the IPS without changing the total rate.

### 0.2.3 [#6](https://github.com/openfisca/openfisca-paraguay/pull/6)

* Technical improvement.
* Details:
  - Ignore ruff rule `CPY001` (missing copyright notice): no file of the repository carries a copyright header, so `make lint` (`lint-files` job) failed on every pull request.

### 0.2.2 [#5](https://github.com/openfisca/openfisca-paraguay/pull/5)

* Tax and benefit system evolution.
* Periods concerned: all.
* Areas concerned: `variables/impuestos/irp`, `variables/beneficios/tekopora`.
* Details:
  - Fix the annual IRP bases, which read monthly variables over a yearly period: `irp_servicios_ingreso_bruto_anual` (`salario_bruto`, `ingreso_laboral_independiente`), `irp_servicios_gastos_deducibles` (`ips_aporte_empleado`) and `irp_capital_ingreso_gravado` (`ingreso_dividendos`, `ingreso_alquileres`, `ingreso_intereses`) now sum the 12 months with `options=[ADD]`. Before, the calculation raised a period error.
  - Add tests in `tests/irp/`.
  - Fix the family aggregations in Tekoporã: `ingreso_familiar_per_capita`, `tekopora_elegible` and `tekopora_monto_total` called `.sum(familia)` / `.any(familia)` on the members' array instead of `familia.sum(...)` / `familia.any(...)`, and `familia.nb_persons(period)` passed the period as a role. Before, the calculation raised `TypeError: 'GroupPopulation' object cannot be interpreted as an integer`. Add tests in `tests/tekopora/`.

## 0.2.1

* **Parameters**:
    * Aligned all parameter YAML files with strict OpenFisca format: `values` entries now use the `value` key per date (e.g. `2020-01-01: value: 80000000`).
    * Updated IRP bareme scale: bracket `threshold` and `rate` use `value` per date; added `metadata.type: marginal_rate`, `threshold_unit: currency`, and `rate_unit: /1`.

## 0.2.0 [#PR_NUMBER](https://github.com/openfisca/openfisca-paraguay/pull/PR_NUMBER)

* **Enhancements**:
    * Added `parameters/units.yaml` with definitions for Guaraní currency, percentages, and years.
    * Updated monetary parameters (minimum wages, bonuses, thresholds) to use `unit: currency`.
    * Cleaned up variables by removing proxy formulas (e.g., estimated IVA, assumed IRP taxable base) to ensure strict adherence to legislation.
* **Documentation**:
    * Added `CONTRIBUTING.md` and `CONTRIBUTING_ES.md` (Spanish translation) to guide contributors.
* **Infrastructure**:
    * Fixed CI workflows to use correct package name and Python version (3.11).
    * Configured `ruff` and `isort` for code quality, matching `openfisca-nouvelle-caledonie` standards.

## 0.1.0

* Initial release of OpenFisca Paraguay.
* Implemented core structure mimicking `openfisca-france`.
* Parameters defined for:
    * Labor: Minimum Wage.
    * Taxes: IRP (Personal Income Tax) for Services and Capital, VAT (simplified).
    * Social Security: IPS contributions.
    * Benefits: Tekoporã, PAAM (Senior Citizens), Disability Pension, School Meals (Hambre Cero).
* Basic logic implemented for IRP, IPS, and listed benefits.
