# R2. Communication Topology and Receiver Observability

**Cycle 4 design brief, 2026-11-29.** The proposed pilot asks whether a solo
researcher using public records can establish a dated sender act and independent,
dated evidence of receiving conduct across the full intended receiver set.
The question comes from the dispatch example and the archive problem in
[“the base has a topology”](../../posts/the-base-has-a-topology.md#a-reply-has-to-leave-its-own-trace).
See the [source record](topology-source-record.md) and the
[accepted third-cycle handoff](third-cycle-synthesis.md#ordered-handoff-and-next-discriminator).

## Why Test Observability First?

The ASF audit verified access to all 36 primary months for each of four project
development lists and the board. At 90 days, only 0 of 34 autonomy-to-coordination
families and 1 of 41 coordination-to-autonomy families were jointly classifiable.
The same counts held at 60 and 180 days. The registered design stopped at G2.
It yielded a reproducible account of missingness, with coding stability and
causal comparisons unreached. This brief is informed by those results and by
their missingness documentation. The pilot would use new prospective intake.
[Accepted audit and gate decisions](../cases/asf-autonomy-coordination-audit.md)

The main measurement difficulty is separating undocumented conduct from genuine
nonresponse. A sender’s orderly archive may coexist with a private reply, an
undated handoff, a response on another channel, or a public record written after
the fact. More retrievable bytes could improve access while leaving this
distinction unresolved. Visible responses may also be selective, for example
if a project documents completed work more often than an abandoned request.

## Candidate Scope and Evidence Rules

Use board-to-project communication as the first candidate direction. Consider
new public ASF board resolutions or formally minuted requests that name one or
more project management committees (PMCs) and call for a specific follow-up.
Start with Ant, HTTP Server, Maven, and Tomcat as a candidate panel because the
previous audit establishes their channel provenance. Registration should decide
whether sender-side volume can plausibly support that panel and intake class.
For the proposed panel, qualify requests whose entire named receiver set lies
inside it. Log exclusions for general notices, mixed-panel requests, and
unresolvable recipients using sender records alone. Conclusions then concern
explicitly addressed requests within the chosen panel.

The intake unit is the opportunity family, one sender decision or request
and its entire explicitly intended receiver set. The measurement unit is the
family × receiver pair. Merge duplicate announcements or reminders of the
same request under one family identity. Create and timestamp a sender-only
intake entry, including every intended receiver, before searching for responses.
If the intake record incidentally discloses a response, record that exposure
and seek independent receiver evidence under the same rules. Early visible
responders never define eligibility or the denominator.

Save source identifiers and versions, the event date or date interval, the
public-by date, capture time, actor role, and the locator linking each
receiving act to the request. Treat authenticated evidence of receiving conduct
such as an attributable public acknowledgement, decision, refusal, or executed
action according to its evidential scope. An acknowledgement alone documents
uptake. Implementation needs its own record. A sender's assertion or an
automated delivery receipt cannot substantiate the receiver's conduct.
Keep independently attested nonresponse separate from undocumented conduct,
unknown actor, and uncertain order. Record overlapping dates as uncertain
unless the sources establish sequence. Code evidence found during a publication
grace period against the date of the act and the same follow-up horizon.

## Candidate Public Channels

| Channel | What to look for | Access and attribution risk |
| --- | --- | --- |
| [Board minutes and calendar](https://www.apache.org/foundation/board/calendar.html), [records directory](https://www.apache.org/foundation/records/minutes/) and [Ant board history](https://www.apache.org/foundation/board/minutes/Ant.html) | Sender action, named recipients, effective date. An attributable project-authored report may supply receiver evidence with its own date and provenance. | Approval and public posting can lag the meeting. The calendar can omit special meetings. A board summary may paraphrase the sender's interpretation. |
| Official development lists for [Ant](https://ant.apache.org/mail.html), [HTTP Server](https://httpd.apache.org/lists.html), [Maven](https://maven.apache.org/mailing-lists.html), and [Tomcat](https://tomcat.apache.org/lists.html) | A dated receiver reply, recorded vote, or explicit follow-up with a message ID. | Archive interfaces and aliases can change. Private PMC discussion, unindexed correspondence, and an ambiguous participant role remain possible. |
| Project-native public issue, repository, or release records, beginning with the [Ant tracker guide](https://ant.apache.org/bugs.html) and [HTTP Server repository links](https://httpd.apache.org/lists.html) | Traceable decisions and executed changes linked to the sender request. | Bot mirrors duplicate mailing-list messages. A commit may describe technical work without identifying an authorized institutional response. |

The registration should specify the source routes and search order per project
and how to log an inaccessible or changed endpoint. Keep public bytes or
versioned records and retrieval receipts where available. Version snapshots
bound when the captured record was public. They cannot date an unseen action
or fill a private archive.

## Proposed Feasibility Decision

The smallest next step is a source-and-intake walk-through on the already
accepted records and synthetic examples, followed by review of a separate
registration. Check that the candidate sender record can define the full
recipient set and that two public traces can distinguish an acknowledgement,
an independently documented implementation, and an unknown response. Use the
walk-through to check channel availability, burden, and plausible sender intake.
Keep any walked-through examples outside the prospective denominator.

As starting estimates for registration, budget four hours for the walk-through
and 24 researcher hours for the pilot. Consider a 12-week intake window keyed
to first observed public sender records, 60 days after the dated sender act
for receiving conduct, and a further 45 days for delayed publication. Preserve
the sender act date separately from first observed publication. Register
explicit handling for delayed sender publication that leaves too little time
to capture likely responses. Freeze calendar dates, cadence, cutoffs, every
source route, intake and follow-up rules, the required evidence fields, and
the reporting threshold before opening intake. Run with public sources and
local tools. Freeze capture or validation code only if the existing tools
cannot execute the registered design.

Propose at least eight eligible families across at least two receiving PMCs
and complete classification in at least 75% of eligible families.
These are provisional workflow thresholds, with the minimum family count
protecting against a conclusion drawn from one well-documented event. Report
receiver-level classification and affirmative nonresponse counts separately,
alongside family counts. Score joint observability on predeclared timing,
role, linkage, and conduct evidence for **every** eligible receiver. An
affirmatively established nonresponse can enter a separate known disposition
when supported across the full follow-up. Propose an additional minimum of
four distinct jointly classifiable families with at least one independently
dated receiving act each, so feasibility requires usable traces of action.
Unresolved pairs stay in the denominators. A complete family with two receivers
counts once in the family rate. Report loss by channel and evidence field and
keep families that share a sender action together.

- **Feasible:** Adequate intake, jointly classifiable families, and enough
  genuine receiving acts support designing a separate causal comparison for
  this kind of public request.
- **Low observability:** Adequate intake with poor joint classification or too
  few receiving acts supports revising the source plan or deprioritizing the
  domain. Preserve each type of missingness.
- **Inconclusive:** Insufficient intake, a material source interruption, or
  exhaustion of the time budget before scheduled follow-up yields a documented
  stop. Report the reached denominator and each uncompleted step and retain
  unknowns. Extending the window or replacing recipients would require a new
  design decision.

## Conclusions and Next Steps

The accepted ASF audit warrants testing the feasibility of recording both ends
of a communication episode. R2 gives that test a candidate intake and a
decision it could inform. CM-07 through CM-09 remain at C1. The question of
causal ordering belongs to a later design. Such a design would measure dated
changes in feasible and permitted routes, case-level receiving acts, and
separately dated institutional outcomes. It would compare route-first and
authority- or production-first sequences against common causes.

The next discriminating action is the bounded walk-through and registration
review. Registration should settle the intake yield, public-by rules, family
and receiving-act thresholds, workload, and stopping criteria before any new
collection. Pilot execution and any subsequent causal design require their own
later-cycle items.
