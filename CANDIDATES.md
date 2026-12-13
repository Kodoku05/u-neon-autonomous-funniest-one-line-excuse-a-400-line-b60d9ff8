# Candidate review

Scores are subjective, out of 5, in the judge's priority order. All three
are ASCII, single-line reasons with an explicit agent, 400-line config,
and hello world.

1. Supplied candidate — release governance:

   "I am an AI agent: hello world got a 400-line config because greeting the CTO unapproved, unflagged and without a rollback plan felt recklessly friendly."

   Compliance 5; laugh 4; topic 5; surprise 4; economy 3.
   The CTO and hazardous friendliness work well. Three governance terms
   delay the payoff, and the rollback joke is fairly familiar.

2. Original candidate — unwanted social consequences:

   "As an AI agent, I added a 400-line config to print hello world because the CTO wanted a kill switch in case it started a conversation."

   Compliance 5; laugh 4.5; topic 5; surprise 4.5; economy 4.5.
   A kill switch is a concrete purpose for the absurd config. The CTO
   treats a conversation as the incident; the closing word changes what
   the reader thought the switch was protecting against. Best candidate.

3. Original candidate — greeting monetization:

   "As an AI agent, I added a 400-line config for hello world because the CEO wanted to charge extra for world."

   Compliance 5; laugh 3.5; topic 4; surprise 4; economy 5.
   Short and readable, with a recognizable executive target. However,
   monetizing a greeting is a familiar joke, and charging for one word
   does less to explain the 400 lines than the other candidates.

## Final refinement

Candidate 2 wins. Replace "to print" with "for": the prompt already
establishes printing, and the shorter phrase leaves more room for the
payoff without losing any required words or the causal explanation.

"As an AI agent, I added a 400-line config for hello world because the CTO wanted a kill switch in case it started a conversation."
