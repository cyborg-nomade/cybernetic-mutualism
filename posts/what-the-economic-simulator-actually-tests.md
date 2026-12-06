+++
title = "what the economic simulator actually tests"
slug = "what-the-economic-simulator-actually-tests"
status = "draft"
excerpt = "a model can make the accounts balance and still get the economy wrong. the point is to make it possible to find out where."
+++

# what the economic simulator actually tests

a Brazilian fiscal argument came with a small challenge. ask an AI
what happens over four years with a balanced primary budget and rising
risk premia. then ask it what happens with the same budget and falling
risk premia. there is a good question underneath this. if investors
demand less to hold Brazilian debt, refinancing can get cheaper. if
that lowers the cost of private credit and supports the real, firms
may invest more and households may buy more. the Treasury can end up
with lower interest costs and a larger economy to tax.

there is also a way to make the answer come out before you have
finished asking the question. give the economy cheaper credit, assume
investment responds strongly, and type in higher growth. compound the
growth and put the results in a chart. the arithmetic can be perfectly
good. the premise that a change in confidence will produce that growth
is where most of the work was supposed to happen.

cybernetic mutualism has to answer for the same shortcut. if i give
an investment program more output in its third year because i have
decided it will be productive, i have written the conclusion into the
input. the simulator is worth building if it can trace how production
would actually change, what has to happen first, and under what
conditions the policy i favor would lose. that is also what the
[Symmetrical Macroeconomic Constitution](https://antinomiaimediata.wordpress.com/?p=4315)
needs from it. the press release can take care of itself.

## what it means for the books to close

suppose a bank lends to a firm. in the usual case the new deposit is
the firm's asset and the bank's liability. the loan is the other way
round. once the firm makes a payment, someone else receives it.
accounting for each of those entries keeps the model from producing
money with nobody liable for it or paying interest to nobody. it
still leaves the question of what the firm will borrow, what the
recipient will spend, and how the bank will respond when the firm
misses a payment.[^accounting]

that is the point of calling a model *stock-flow consistent*. what
happened during the period has to reconcile with what each sector
owns and owes at the end, allowing for things like valuation changes.
when the real falls, the domestic value of a foreign-currency
liability can rise even if nobody borrows another dollar. put that
change in the accounts. the whole economy can use the same consistent
ledger and still behave in many different ways. the rules for spending,
lending, setting prices, and investing belong to the part of the
model that can be wrong.

our own project notes report a first prototype with households,
firms, banks, a consolidated government, and the rest of the world.
it had loans and deposits, bonds and interest, taxes, trade, reserves,
an investment lag, and an experimental rule for changing policy.
the notes report that the financial checks passed and that the
long-run fiscal paths remained problematic. the physical capital
accounts still needed work. i could recover the account of those
runs, and the executable package is still missing from the sources
available to me. the results belong to the record of an experiment
someone reported, with the work of reproducing it still ahead.[^prototype]

## the plant is there

the reported development scenario had higher output and much more
capacity than the reference case. the share of capacity in use fell.
that can happen without any contradiction. production can rise
while capacity rises faster. even the published summary figures
need checking. if the tabulated output and capacity are for the same
period and in the same units, their quotient does not reproduce the
reported utilization figure in the development case. the original
series and definitions would tell us whether they refer to different
things or whether the numbers need correcting.[^prototype]

there is a worldly version of the distinction. [Araucária made a
first batch of urea](https://antinomiaimediata.wordpress.com/?p=4318)
in April. the oxygen compressor failed the next day. the plant's
design capacity remained on paper, and the amount of urea it could
send to a farmer changed abruptly. an operational plant can also
run below capacity because orders are weak or it lacks feedstock.
those failures call for different decisions. repair the compressor
if it is broken. secure feedstock if it is missing. find out who can
actually buy the output before you spend money building a second
line.

investment starts creating demand as people get hired and equipment
is ordered. it increases what can be produced only as the necessary
parts come together and the installation works. if critical machinery
is imported, the plan can put pressure on foreign payments before it
saves on imports. a depreciation can raise those costs or disrupt
construction. if the plant eventually gets useful output onto the
market, it can ease a shortage and generate incomes that help support
tax receipts. this is why the
[real limits of public spending](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/posts/the-real-limits-of-public-spending.md)
change over time. more effective demand and a working addition to
supply are two events. a model needs room for the first to happen
without the second.

## give confidence a fair fight

the four-year exercise in the project notes started with two paths
for risk premia, one easing and one under stress. each had a version
that kept the original spending mix and a version that moved some
spending toward a named productive bottleneck. the primary balance
was set to zero throughout, and the real growth paths were entered as
assumptions. the figures showed what followed from those inputs. in
all four paths the ratio of debt to GDP still rose. a faster-growing
economy can carry a given debt more easily and still face interest
costs that outrun nominal growth.[^fouryears]

keep that comparison, and give both sides a way to disappoint us.
start them with the same stocks and the same budget envelope. at each
financing path, ask what changes when orders go toward a bottleneck
whose repair has a cost, a delivery date, and a chance of failing.
then put both versions through the same external shock. if a project
slips, count the demand for labor and imported equipment while the
promised output is still absent. if a lower premium fails to reach
firms that want to borrow, count the saving on Treasury interest
without awarding an investment boom. compare employment, purchasing
power, output that reaches buyers, and external exposure alongside
inflation and debt.

for that controlled comparison one can hold the initial budget mix
and funding assumptions still long enough to ask what each change
does. then let revenues, financing costs, and possibly the premium
itself respond. a zero primary balance agreed at budget time is a
different thing from forcing a zero outturn every year. if tax
receipts fall and you preserve the target, specify what is cut or
who pays more. if a rule raises yields whenever debt rises, give the
rival account a chance too. better delivery and a larger tax base
can improve how creditors assess the same debt. the model should
be able to produce either sequence with assumptions we can defend.

## a rule is only as fast as the evidence it receives

there was a separate attempt to see what the SMC would have
recommended at earlier points in Brazilian history. the project
discussion reports that its annual rule entered 2009 recommending
selective cooling. by January 6, IBGE had published a second
consecutive monthly fall in industrial production, with the decline
accelerating. Copom cited weakening activity in its January meeting
and cut the Selic. the release that showed the much larger December
industrial fall came later. an annual rule that waits for the year to
finish arriving can look very orderly while the economy is already
going in the opposite direction.[^vintage]

the reverse problem matters too. a large depreciation ought to
trigger a check on the demand for foreign currency and the reserves
available to meet it. Brazil entered 2015 with substantial reserves,
even as the country faced recession and exchange-rate pressure.
the IMF's assessment judged that buffer adequate by several measures.
that does not settle what monetary or fiscal action Brazil needed.
it shows why a rule that treats a falling currency alone as proof of
an imminent funding crisis can misdiagnose the problem.[^reserves]

there is a strong temptation to “fix” both mistakes by adding
provisions that would have recognized the events we already know.
the new rule should earn its place by doing better than a simple
alternative with the same releases and decision dates, including
ordinary years when an emergency switch would have done damage.
comparing the recommendation with the policy that happened tells us
whether they coincide. finding out what a different policy would
have done is another job. if an annual rule misses a turn, a
shorter review interval is a hypothesis worth trying, not a result
we already own.

the conclusion i draw is narrower than a defense of either the
development program or the austerity that would displace it. compare
what happens to the claims people hold with what happens to the
things they can use. keep jobs, the purchasing power of wages, and
reliable services in the picture when the debt arithmetic looks bad.
keep financing and prices in the picture when the productive plan
looks good. the people running a plant or waiting for the bus have
their own evidence about whether a plan works. build it into the
decision while there is time to change course. insist that the same
model can describe a useful project,
a wasted one, and an economy that cannot use what it has. a tool
that leaves us able to recognize all three can help us change a
decision before the people living with it have to pay for our
certainty.[^record]

[^accounting]: [Wynne Godley and Marc Lavoie's SFC fiscal model](https://www.levyinstitute.org/pubs/wp_494.pdf), [the Bank of England on lending and deposit creation](https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-creation-in-the-modern-economy), and [Gennaro and Francesco Zezza on matching model accounts to a country's data](https://www.levyinstitute.org/publications/on-the-design-of-empirical-stock-flow-consistent-models/).

[^prototype]: the [prototype record](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/research/decisions/economic-simulator-source-record.md#what-the-prototype-notes-report) describes the reported runs, the limits of the available artifacts, and the utilization arithmetic. these were hypothetical model units.

[^fouryears]: the [four-year exercise](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/research/decisions/economic-simulator-source-record.md#the-four-year-confidence-exercise) used assumed trajectories. the [Treasury's debt report](https://www.tesourotransparente.gov.br/publicacoes/annual-debt-report-adr-ingles/2025/114) shows where maturity, indexation, and refinancing enter a comparison with Brazil.

[^vintage]: [IBGE's January 2009 release listing](https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa.html?date=1550750430&start=3260), [the January Copom minutes](https://www.bcb.gov.br/publicacoes/atascopom/21012009), and [IBGE's December industry release, published in February](https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/13607-asi-de-novembro-para-dezembro-producao-industrial-recuou-124). the [source record](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/research/decisions/economic-simulator-source-record.md#the-reported-historical-exercise) distinguishes the reported recommendation from the historical record.

[^reserves]: [the IMF's assessment of Brazil entering 2015](https://www.elibrary.imf.org/view/journals/002/2015/121/article-A001-en.xml) and [its reserve-adequacy guidance](https://www.elibrary.imf.org/view/journals/007/2016/018/article-A001-en.xml). reserve cover is a question about plausible foreign-currency needs alongside the size of the buffer.

[^record]: the [source record and R5 verification brief](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/research/decisions/economic-simulator-source-record.md) lay out the accounting, scenario comparison, and historical checks.
