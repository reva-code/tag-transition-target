# Tag Transition Target

A small sandbox codebase for the [tag-transition-pipeline](https://github.com/) project.

When a ticket transition matches a rule in that project's `config/rules.yaml`,
the consumer hands the ticket's description off to Claude, pointed at this
repo, to actually do the described work — then commits and pushes the
result here.

This repo is deliberately tiny and low-stakes: a couple of small, clearly
scoped functions with real (small, safe) gaps to fill in, so a match
produces a genuine, visible commit rather than a simulated one.
