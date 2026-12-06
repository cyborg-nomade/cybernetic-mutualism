# The Economic Simulator: Source Record and Verification

**Cycle 4 item 10, 2026-12-06.** Research record and redevelopment handoff
extending the [R5 research brief](fiscal-productive-sustainability-source-record.md).
The evidence has three distinct origins: a reported stock-flow consistent
prototype, an illustrative four-year exercise with assumed growth paths,
and a separate historical exercise applying a proposed fiscal and monetary
rule. Only the arithmetic and documentary checks described here were
independently reproduced.

## Provenance and Public Sources

| Record | Contents and limits |
| --- | --- |
| “Mutualismo Cibernético,” November 17, 2026, thread 6af9f8fe-b160-83eb-83d1-23efa1cb7f7d | The conversation announced a theoretical v2.1 draft on the dynamic productive constraint and fiscal-productive sustainability and an executable SFC v0.1. It includes a six-scenario summary. It reports seven passing tests, a ZIP extraction and rerun, problematic long-term fiscal trajectories under all scenarios, and incomplete physical capital accounts. The checks, inputs, and source code are unavailable for verification. This is a separate v2.1 from the November 28 temporal sovereignty draft. |
| “Responder sobre inflação estrutural,” November 24, 2026, thread 6b00d21a-090c-83eb-8f3f-712aacff6e35 | Records the challenge to compare rising and falling risk premia, and the reply's four illustrative paths with and without a change in spending composition. The summarized November figures and future paths are not used as current Brazilian observations. |
| “Public spending views comparison,” October 14, 2026, turn 5c2222dc-0ebb-47c4-b0cf-50eda93cd844 in thread 691370e6-309c-8329-b5d9-461ac917d6bb | Reports posture classifications for years from 1985 onward and a separate comparison of first years of presidential terms. It describes an amendment to the external stress criteria and proposes a fast override after the 2009 case. The recovered conversation does not include runnable decision rules, complete input vintages, or a scoring record. |
| [Godley and Lavoie, Fiscal Policy in a Stock-Flow Consistent Model](https://www.levyinstitute.org/pubs/wp_494.pdf), [Zezza and Zezza, On the Design of Empirical Stock-Flow-Consistent Models](https://www.levyinstitute.org/publications/on-the-design-of-empirical-stock-flow-consistent-models/), and [Bank of England on money creation](https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-creation-in-the-modern-economy) | The first two explain how model transactions and balance sheets fit together, and why an empirical model should start with the actual institutions and financial data of the economy. The bank article supports the simple loan and deposit example. These do not supply behavioral estimates or coefficients for Brazil. |
| [Brazilian Treasury annual debt reports and statistics](https://www.tesourotransparente.gov.br/temas/divida-publica-federal/estatisticas-e-relatorios-da-divida-publica-federal/), [BCB Financial Accounts Statistics](https://www.bcb.gov.br/en/statistics/financial-accounts-statistics), and [IBGE national accounts](https://www.ibge.gov.br/estatisticas/economicas/contas-nacionais/9052-sistema-de-contas-nacionais-) | Candidate sources for maturities, indexation, sectoral financial stocks, counterpart assets and liabilities, output, and income. Reconcile dated sources, financial versus nonfinancial accounts, and debt perimeters before calibration. Federal public debt, general government gross debt, and consolidated public-sector figures cannot be substituted without a bridge. |
| [IBGE input-output matrix](https://www.ibge.gov.br/estatisticas/todos-os-produtos-estatisticas/9085-matriz-de-insumo-produto.html), [FGV IBRE industrial survey](https://portalibre.fgv.br/sondagem-da-industria), and [R6's fertilizer case](adaptive-industrial-policy-source-record.md) | Historical input-output weights help identify possible import and input links. Surveyed utilization is distinct from engineering capability, and both are distinct from delivered output. The 2015 matrix cannot be treated as a current input recipe. Use dated plant, dispatch and delivery records where a project supplies the claimed increase in capacity. |

The cited prototype links in the first discussion point to session-local
artifacts and were unavailable among the recovered conversation attachments.
The repository's tracked models concern the antinomy experiments. The
macroeconomic package and input files were absent from the repository and
its visible Git history. Recover the originally named files before asserting
a reproduction of the prototype. The principal search names are
`Mutualismo_Cibernetico_Pacote_Pesquisa_v2_1_SFC_v0_1.zip`,
`Mutualismo_Cibernetico_Restricao_Dinamica_SFP_e_SFC_v2_1.md`, and
`sfc_mutualismo.py`. The chat report names tests and CSV and JSON outputs
within the package.

## What the Prototype Notes Report

The notes describe households, firms, banks, a consolidated government,
and the rest of the world. Consolidation is a modeling boundary. It obscures
the different operations of the Treasury and central bank and cannot
stand in for a statement about institutional authority. The model
reportedly includes credit creation, bonds, taxes, trade, reserves, delayed
productive investment and experimental policy feedback. Its six reported
cases were reference, fiscal adjustment, effective development, an
inefficient project, an external shock, and adaptive control. A reported
period is not identified with a year.

| Reported after 20 periods | Output | Capacity | Reported utilization | Output divided by capacity from displayed figures |
| --- | ---: | ---: | ---: | ---: |
| Reference | 90.9 | 145.5 | 62.5% | 62.47% |
| Fiscal adjustment | 81.3 | 115.8 | 69.9% | 70.21% |
| Effective development | 105.3 | 259.1 | 41.6% | 40.64% |
| Inefficient project | 104.3 | 147.7 | 70.8% | 70.62% |
| External shock | 92.1 | 258.8 | 36.4% | 35.59% |
| Adaptive control | 92.9 | 193.6 | 47.8% | 47.99% |

Output and capacity are in stated arbitrary units. The last column is a
documentary arithmetic check, not a simulator output. If the numerator
and denominator are same-period comparable quantities rounded to one
decimal, the effective-development ratio could range from about 40.61%
to 40.67%, which does not account for the reported 41.6%. The same simple
check misses the reported foreign-shock value. Retrieve time indexes,
units, any averaging conventions, and raw series before deciding whether
this is a labeling or calculation issue. Both the reported utilization
and the displayed quotient are lower in the effective-development case
than in the reference case. The comparison supports examining that
possibility, not a magnitude or a successful fiscal trajectory.

For an independently checkable physical identity, reconcile opening
capacity, additions that have entered service, efficiency changes, and
retirements or depreciation on the same perimeter. Keep work in progress
and usable capacity separate. Assign outages, demand, labor, and
intermediate inputs to explicit mechanisms. A positive modeled capital
stock need not imply output can reach a buyer. The R6 case documents a
short urea commissioning run followed by an equipment failure, with
subsequent reliable supply still unverified in the source record.

## The Four-Year Confidence Exercise

The discussion set a cash primary balance of zero throughout as one
interpretation of “neutral” and assumed a reallocation to investment
equivalent to 1% of GDP in two cases. It did not establish the availability
of those resources. Real GDP growth and population growth were inputs.
Compound the GDP rates and divide by cumulative population growth.

| Case | Financing | Spending composition | Assumed real growth, 2027–30 | Recomputed four-year real GDP per capita gain |
| --- | --- | --- | --- | ---: |
| A | Stress | Reference | 0.5%, 1.1%, 1.5%, 1.8% | 3.32% |
| B | Easier | Reference | 1.8%, 2.6%, 2.8%, 2.9% | 8.73% |
| C | Easier | Reallocated | 1.8%, 2.9%, 3.3%, 3.5% | 10.22% |
| D | Stress | Reallocated | 0.5%, 1.3%, 1.9%, 2.4% | 4.55% |

The population assumption is 0.4% annually. The check applies
`product(1 + growth[t]) / 1.004**4 - 1` to the displayed assumptions.
The resulting ranking follows the assumed output paths. The original
exercise also reported higher terminal debt ratios in all four cases.
It used consumer inflation in place of the GDP deflator, ignored
stock-flow adjustments, and reported ranges rather than full year-by-year
vectors for effective interest and inflation. Exact terminal debt paths
cannot be reconstructed from those ranges alone. See the [debt
arithmetic in the fiscal-adjustment record](brazil-fiscal-adjustment-source-record.md#assumptions-and-debt-arithmetic)
for a consistent perimeter, GDP denominator and stock-flow adjustments.

A later controlled comparison should cross common risk-premium paths
with the two spending compositions, under common starting balances,
external demand, and world prices. Hold prescribed policy inputs fixed
long enough to identify their conditional effects. For a test with an
external shock, apply it consistently to all four cases and allow the
import bill, exchange rate, reserves, and usable output to respond under
the same rules. In a separate run, let receipts and investor pricing
respond endogenously. Compare an ex ante budget target with the actual
outturn. If the target is enforced, account for the induced response
through specific taxes, transfers, or outlay cuts. Assess how
maturities, indexation, investment lags, import requirements,
completion rates, and the strength of the credit response can reverse
the ranking. Preserve cases where the cheaper credit fails to induce
investment, the public project fails, or both happen.

## The Reported Historical Exercise

The reported annual procedure used lagged aggregate indicators and
assigned selective cooling entering 2009. The next exercise should
account for release dates, revisions, and the historical data perimeter,
not only the reference period of each observation.

| Date | Public observation and relevance |
| --- | --- |
| January 6, 2009 | [IBGE's contemporary release index](https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa.html?date=1550750430&start=3260) dates the November industrial release to January 6. The release showed a second monthly decline, with November down 5.2% on a seasonally adjusted basis. The [archived November bulletin](https://ftp.ibge.gov.br/Industrias_Extrativas_e_de_Transformacao/Pesquisa_Industrial_Mensal_Producao_Fisica/Fasciculos/Fasciculo_Indicadores_IBGE_Brasil/2008/pim-pf-br_200811caderno.zip) is a candidate source for the original series and release perimeter. |
| January 20–21, 2009 | The [140th Copom meeting minutes](https://www.bcb.gov.br/publicacoes/atascopom/21012009) refer to the November industrial figures and weakening activity, including lower capacity use and confidence. The [decision announcement](https://www.bcb.gov.br/en/monetarypolicy/copomstatements/2139) records a cut from 13.75% to 12.75%, effective January 22. This shows an actual switch and available evidence, without identifying a counterfactual or dating the switch a mechanical rule would have made. |
| February 3, 2009 | [IBGE's December industry release](https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/13607-asi-de-novembro-para-dezembro-producao-industrial-recuou-124) recorded a substantially larger December decline. It was unavailable at the January meeting. |
| End 2014 and 2015 | The [IMF's 2014 consultation staff report](https://www.elibrary.imf.org/view/journals/002/2015/121/article-A001-en.xml), published in 2015, assesses reserves above multiple benchmarks. The [2016 staff report](https://www.elibrary.imf.org/view/journals/002/2016/348/article-A001-en.xml) reports adequate cover through 2015 despite depreciation and weakening activity. Its [reserve-adequacy guidance](https://www.elibrary.imf.org/view/journals/007/2016/018/article-A001-en.xml) treats import needs, short-term debt, resident and portfolio outflows, and other liquidity drains separately. Reserve adequacy is evidence about vulnerability, not about the correct fiscal stance. Later reports cannot be inserted into an earlier decision vintage. |

Freeze a simple benchmark, such as a quarterly response with a
documented industrial and price trigger, and the proposed rule before
testing additional episodes. Compare them on the same dated decision
opportunities, then probe misses, false alarms, persistence, and
reversals. Use the 2008–09 episode to debug vintage handling, and
reserve separate episodes to evaluate whether the override and
reserve screen improve on the benchmark. Check how a decision
affects workers and service users as well as prices and funding.
An observed match between a recommendation and the action actually
taken cannot identify the effect of the unchosen policy.

## Redevelopment and Publication

The next research item should deliver an executable model and a results
release. Retain the prototype, confidence comparison, and historical
rule exercise as separate lines of evidence.

1. **Check for the original package.** Use the filenames and conversation
   references above for one bounded archive check. If the package is
   recovered, freeze the code and inputs and rerun the reference and
   effective-development cases. Compare period, units, output, capacity,
   and utilization against the recorded figures. Otherwise, record the
   recovery outcome and proceed with an independently specified model.
2. **Redevelop a minimal baseline.** Specify the institutional sectors,
   initial balance sheets, transaction flows, valuations, and timing.
   Keep work in progress, commissioned capital, usable capacity, and
   delivered output distinct. Implement a baseline with one productive
   bottleneck and tests for financial closure and physical accumulation.
   Commit the assumptions, input versions, run command, and reproducible
   outputs alongside the code. Start with transparent illustrative inputs,
   then reconcile any calibration to observed Brazilian series.
3. **Run comparisons that can change the conclusion.** Cross easier and
   stressed financing with the reference and bottleneck-investment
   budgets. Compare a fixed-policy baseline with the adaptive rule under
   the same shocks. Report when altered lags, import requirements,
   utilization or financing terms reverse the ranking. Keep real-time
   historical testing separate from what an illustrative run establishes.
4. **Publish the verified findings.** Release the runnable model, input
   snapshots or retrieval instructions, test and scenario output, and a
   results note that states what was reproduced, which mechanisms the
   scenarios expose, and which claims require empirical validation.
   Prepare a public results post for review using the verified release,
   including negative or inconclusive findings that affect the claim.

## Conclusions and Next Steps

The surviving records support a distinction between financial closure,
productive capacity, and usable output. The four-year exercise is
recomputable for income per capita conditional on assumed growth. The
prototype's financial identities and exact results remain unverified,
and the surviving utilization figures expose a definition or
reconciliation question. The historical records establish that
pre-meeting evidence of weakness existed in January 2009. They do
not validate the policy override. This extends R5 by identifying
separate recovery, accounting, and historical checks. Start with the
bounded package check and the specification of a minimal executable
baseline. If the original is recovered, use its price basis, time index,
and raw outputs to test the reported reference and development runs.
Carry the results forward to the planned research release once their
conditions and limits can be reproduced.
