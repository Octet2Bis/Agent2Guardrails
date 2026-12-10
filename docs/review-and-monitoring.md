# Review and monitoring

## What happens to an output

1. The fixed checks run on every output.
2. An output with a flag is **held**: it is not used. It goes back to the agent once, with the flag in the instructions. If the new output is flagged again, it goes to a person.
3. An output without a flag **passes**. A stable 20 % sample of passing outputs (same output, same answer) is read by a person anyway, to find what the checks do not see.
4. A first email is never sent without the operator's go, whatever the checks say.

`python -m audit.run` writes `out/<set>/review_queue.csv`: held outputs with their flags, and the sampled ones.

## What to watch after each batch

`python -m audit.report` gives, for the batch:

- the share of outputs held, by check;
- by model and output type: outputs, held, tokens in and out per output, and tokens per **usable** output (held outputs still cost tokens).

| Signal | Action |
|---|---|
| One check holds more than 10 % of a week's outputs | Read the held outputs; change the agent's instructions or move the field to a fixed rule (see [error-catalogue.md](error-catalogue.md)). |
| The share held doubles against the last four weeks | Look for a change: model version, source format, a new kind of post. |
| The review sample finds an error no check flagged | Add the case to the fixtures with its planted kind; write a check if code can decide it, or list it as judgment. |
| Tokens per usable output rise | Compare held shares by model; a cheaper model that is held more often can cost more per usable output. |
| A check flags outputs a person finds correct | Note the wording; loosen the check only with a fixture showing both cases. |
