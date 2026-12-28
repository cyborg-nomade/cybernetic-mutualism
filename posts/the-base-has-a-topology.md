+++
title = "the base has a topology"
slug = "the-base-has-a-topology"
status = "draft"
excerpt = "who can reach whom, who can change the route, and what happens before the reply arrives?"
+++

# the base has a topology

at eight in the morning, one repair shop needs a fixture that another shop has
sitting idle. by ten, the first shop has to give up its machine slot. both shops
have terminals on the same network. the request goes into a dispatcher’s queue,
which will only be checked at eleven. at eleven, the system can tell you precisely
when coordination failed. this is an excellent feature for whoever has to write
the report. but it's not much use for anyone else.

in the [1859 preface to *A Contribution to the Critique of Political Economy*](https://www.marxists.org/archive/marx/works/1859/critique-pol-economy/preface.htm),
Marx calls the ensemble of relations of production "society’s economic
foundation". take that seriously enough to ask how people keep those relations
going: a work order has to reach a shop, a debt has to be recorded somewhere,
and a group that wants to refuse an order has to learn whether others will
refuse it too. each of these acts costs somebody time and work. make the return
trip expensive enough and a perfectly good right to consult your counterparts
can expire in the queue. this is the material claim behind
[communication in the manifesto](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/MANIFESTO.md#3-communication-is-material).

## three terminals and a morning’s work

take the repair shops as a toy example. the nodes are the authorized desks at
shop A, shop B, and dispatch D. a directed edge means that one desk can send a
request or a reply straight to the other desk’s inbox through the work-order
system. it says which way a message can go. it takes separate evidence to say
whether anybody sent one. assume this is the only authorized channel for
arranging a loan.

the terminals, cables, and server are the physical substrate. the equipment
and messaging software can support direct delivery between any pair of desks.
the federation owns the equipment and delegates control of the address book
and permissions to dispatch. in its relay configuration there are four
permitted edges, A to D, D to A, B to D, and D to B. getting a request from A to B
means going through D, whose staff must forward it. the reply has to make the
reverse trip. a desk can have a return path on paper and still run out of day
before a reply comes back.

suppose the federation enables two additional edges, A to B and B to A, on the
same equipment. the desks already have authority to lend and borrow the fixture.
dispatch still administers the system. the fixture and the machine time still
have to be available. what changes is that the shops can complete a round trip
before ten without waiting for somebody at D. D still has a use for requests
that need a federation-wide view of scarce parts. for this loan, its queue was
the only permitted way through.

now follow the message. A sends the request at eight, B reads it and confirms
at eight-fifteen, and the fixture is fitted before ten. the sent request and
the confirmation are communication. the fitting and the use of the booked
machine slot are outcomes a work record could establish. a delivery receipt
would tell you when the message reached B’s inbox. B’s reply would tell you
that someone there took it up. recording all five things as edges would give
you a beautiful graph in which the work had already happened by definition.

the network in this example changes what cooperation can get done inside a
deadline. who has the right to lend the fixture, who can revoke the messaging
permissions, and who gets paid for the job are separate questions. a direct
channel can help people exercise rights they already have. people can also use
that channel to organize over rights they want. whether they succeed depends on
what they can learn from one another in time and what they can do once they know.

## who put dispatch there?

run the sequence from the other end. suppose the federation first takes
binding control of machine bookings and makes dispatch responsible for keeping
the shops supplied in priority order. dispatch then configures the terminals
so that work orders pass through its desk. here political authority creates the
route. the route can subsequently reinforce that authority by making dispatch
the only desk with a view of what every shop needs. the arrangement can keep
reproducing itself long after the people who voted for it have gone home.

there is a production-first version of this in Marx’s account of
[cooperation in *Capital*](https://www.marxists.org/archive/marx/works/1867-c1/ch13.htm).
capital assembles workers and means of production at a scale that calls for
direction. under capitalist control, directing common work also becomes a way
to extract surplus. the way instructions pass from managers to foremen to
workers has an explanation in how the work and its ownership are organized.
that sequence gives anyone who claims priority for communication something
harder to beat than a theory in which orders travel by magic.

to distinguish the accounts, let's look for the first consequential change. if
direct routing comes first and independently recorded replies precede completed
loans, we should compare those loans with similar opportunities still using dispatch,
as well as check that both sets of desks already had lending authority and that fixtures,
staff, and machine slots were available on comparable terms. if a change in
who assigns machine time comes first and the new work-order routes follow it,
we should look for the decision and its implementation before crediting the network with
creating the new division of labor. a shared shock, such as a sudden shortage,
might prompt both changes. the sequence matters, and the reason each step
happened matters too.

## a book with an address

in electoral Saxony, a [1527 order](https://digi.hadw-bw.de/view/eko1/0170)
authorized named visitors to inspect parishes and schools. the Heidelberg
Academy’s [account of the 1528 instruction](https://drw-www.adw.uni-heidelberg.de/hdhs/objekte/210.htm)
connects its preparation to what the visitation commission had learned. the
[printed instruction as edited by Sehling](https://digi.hadw-bw.de/view/eko1/0177)
names the pastors of electoral Saxony in its title. here an authority
commissioned an inspection and experience from that work helped produce a
text addressed to particular people. a press gave the instruction a
reproducible form. the order and the book tell us who was authorized and who
was addressed. tracing which parishes received the instruction and changed
their practice would take other records.

earlier print circulation might have mattered to the choice to commission the
visitation in the first place. this [project’s print and Reformation evidence pass](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/research/cases/print-reformation-evidence-pass.md#saxony-authorization-text-and-territorial-selection)
finds a specific sequence of institutional selection. it has yet to establish
comparable routes or exposure across the cases. the narrow sequence is already
interesting. someone had to turn scattered experience into instructions that
could reach another parish, and someone had to make the instructions count.

## a reply has to leave its own trace

an archive can preserve the sign that a door was open and very little about
who walked through it. the Apache Software Foundation’s own [governance primer](https://www.apache.org/foundation/governance/)
describes centrally managed infrastructure and delegates project management to project
committees. a mailing list, the power to change how it works, and a committee’s
power to decide a release are three different parts of the arrangement.

this [project’s audit](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/research/cases/asf-autonomy-coordination-audit.md#g2-identifiability-fails-at-every-horizon) verified access to the required public archives for four projects
and the board over 36 months. it then asked whether there was enough evidence to
classify the timing and conduct on both ends of the registered opportunities.
at the primary 90-day horizon, zero of 34 families could be classified in the
direction from local choices to changes in foundation–project commitments.
one of 41 could be classified in the direction from foundation actions to
changes in local options. the counts were the same at 60 and 180 days. a
family can have several intended receivers, and one documented response can leave
the rest of the family unclassifiable. the comparison stopped at that gate,
with coding agreement and the causal accounts still to be tested.

a public message can document that a sender asked for something, but did the
intended committee take it up? when, and in what capacity? the next [research brief](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/research/decisions/communication-topology-observability-brief.md)
proposes picking a future intake window, recording the full intended receiver
set from sender records, and looking for independently dated receiving acts.
silence in the public record stays unknown unless there is affirmative evidence
of nonresponse. the pilot’s job is to see whether enough of those acts can be
documented to make a causal comparison worth designing.

the base has a topology in this sense: people reproduce a social relation
through routes they can use, on clocks they have to live by. property and
political authority can build those routes and decide who is entitled to
redraw them. a route can then help keep the order that installed it in place,
or give people time to do something together that the order never budgeted
for. if i wanted to know which happened, i'd look for the dispatch rule, the reply,
and the work record. the wiring diagram can go on the wall.
