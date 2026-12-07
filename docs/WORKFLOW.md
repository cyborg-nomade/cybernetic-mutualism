# project workflow

## unit of work

Each research cycle is coordinated in its own chat. The chat retains the
decisions, dependencies, and handoffs that connect the cycle's individual
research items. Separate chats remain appropriate for editorial,
infrastructural, or exploratory work outside the active cycle.

Branches and pull requests remain item-sized:

```text
cycle chat → item branch → commits → pull request → review and merge
           → next item branch → commits → pull request → review and merge
```

This keeps the cycle's reasoning in one conversation without forcing models,
essays, evidence passes, and decision records into one oversized review.

## lifecycle

1. Start a new chat for a declared research cycle and record its completion and
   decision criteria. Run the Mutualism project sync at cycle opening.
2. Select the next item whose dependencies are satisfied.
3. Update local `main` from `origin/main` before creating the item branch.
4. Create a descriptive feature branch for that item.
5. Keep the item's deliverables on that branch, including texts, sources,
   models, code, data, and documentation.
6. Validate the deliverables in proportion to their form: check citations and
   claims, run tests for code, and inspect rendered publication drafts.
7. Commit coherent milestones as the work develops.
8. Open a pull request against `main` that summarizes the
   deliverables, unresolved questions, and verification performed.
9. The project owner reviews and merges the pull request. For an essay PR,
   owner approval authorizes publication of the reviewed essay. Verify its
   WordPress outcome using the [publishing runbook](PUBLISHING.md).
10. Return to the cycle chat, update `main`, and select the next unblocked item.
11. Close the chat only when the cycle's decision record applies its declared
    completion criteria or explicitly records why the cycle stopped.

## cycle-opening Mutualism sync

At the start of every cycle, review the ChatGPT project named **Mutualism**.
Use the previous cycle's dated intake and topic map to find new or revised
threads and older material that still lacks a disposition. Read the relevant
turns and identify their originating conversation. Match them to existing
essays, claims, and research briefs before creating new items.

Record a dated intake in the cycle plan or its source record. Give each
selected topic a destination, such as a new essay, an addition to an existing
draft, or a research question for the queue. Record when a source or part of
the catalog could not be accessed. Carry forward dispositions for covered or
deferred topics so the next cycle can see what changed. Summarize the ideas
needed for the work and keep private conversation text and links in the
coordinating chat. Verify claims independently for publication and use the
approved cycle scope when deciding which research can proceed.

Follow-up work may remain in the same branch when it is necessary to complete
that item's outcome. A materially separate item normally receives a new branch
and pull request while remaining in the same cycle chat.

## branch names

Use short lowercase names separated by hyphens. Prefer the subject of the work
over a generic task number, for example:

```text
manifesto-point-01-antinomies
case-platform-cooperatives
simulation-federation-topology
publishing-citations
```

The pull-request title should describe the outcome rather than repeat the branch
name mechanically.

## merging

Do not commit new project work directly to `main`. After a pull request is
merged, update local `main` before starting the next item branch. Delete merged
feature branches when convenient; the pull request and Git history preserve the
record.
