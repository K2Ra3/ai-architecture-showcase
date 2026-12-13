# A Deterministic Trading Core

**Markley Ra** · Paper trading research · Python 3.12 · [Run the example](#run-the-example) · [Review the tests](test_replay_demo.py)

A simulator reports a fill of three units. The acknowledgement gets lost, so the same message arrives twice. A second fill also happens to be three units. **How many units should the portfolio hold?**

The answer is six. Counting messages gives nine. Deduplicating by quantity gives three. The distinction that matters is the identity of the event.

I am building a paper trading system around questions like this one. AI can help propose strategies and generate test cases. A deterministic core decides which changes are allowed and records the reasons. This repository contains an independent example with synthetic data. The underlying research system remains private.

## Run the example

Download this repository, open a terminal in its directory and run these commands with Python 3.12. The example uses the standard library and needs no network access, account or API key.

```sh
python3 replay_demo.py
python3 -m unittest -v test_replay_demo
```

The [demo](replay_demo.py) starts with an empty balance and prints one decision per message.

```text
A +3  applied    balance=3
A +3  duplicate  balance=3
B +3  applied    balance=6
A +4  conflict   balance=6
C +2  blocked    balance=6
```

The fourth message changes the amount associated with A. The example keeps the original amount and stops accepting new events. C is valid on its own, but the conflict remains unresolved.

**Try changing the order.** Put the four-unit A first. The first A now counts for four, and the next A stops processing new events before B arrives. Replay guarantees a consistent result for a fixed sequence. A different order can change the result.

The nine public tests exercise a thousand deliveries of one event, interleaved retries, conflicting amounts, invalid input and repeatable replay. The example models a single stream in memory. It cannot establish crash recovery, concurrent writer safety, live execution or profitability.

## Where decisions belong

This diagram shows the intended division of responsibility. The public example illustrates only the event decision and its trace.

```mermaid
flowchart TD
    A["Market observations"] --> B["Input adapters"]
    B --> C["Strategy or model"]
    C -->|Proposal| D{"Core authorization"}
    D -->|Allowed| E["Paper simulator"]
    D -->|Denied| H["Decision history"]
    E -->|Event| F{"Core event check"}
    F -->|New| G["Portfolio update"]
    F -->|Retry or conflict| H
    G --> H
```

- **Authority.** A model may suggest an action. It cannot grant itself permission or edit balances.
- **Accounting.** A proposal alone has no economic effect. Only an accepted execution event can change the portfolio.
- **Replaceability.** A new data provider or strategy should leave the accounting rules intact.
- **Review.** A reviewer should be able to reconstruct which input led to each decision, including rejections.

## Engineering milestones

| Stage | Evidence and scope |
| --- | --- |
| Paper simulation baseline | Built a simulated path from market observations through strategy decisions, risk checks and portfolio updates. The private baseline suite reported 332 passing tests. |
| Event identity experiment | Added 17 tests on a private feature branch. The 349-test run includes checks for transaction rollback, process exit and subsequent database reads. The change was under review at the time of this report. |
| Public demonstration | The nine tests in this repository can be rerun independently. They are separate from the private suite. |

**Evidence boundary.** The private counts are author-reported results from two CI runs. Reviewers cannot reproduce those counts from this repository. The public checks cover only the example above.

## How I work with AI

I set the scope and decide when implementation may begin. One AI assistant drafts a contract and implements a bounded change. A second assistant reviews a fixed revision, looking for inputs that two implementers might interpret differently. I ask for an executable counterexample when possible and keep the decision to merge separate from the test result.

Here is a review question you can try on the demo. If the same event arrives with a different amount, should the program silently ignore it? A test that checks only the final balance would miss that mistake. The [conflict test](test_replay_demo.py) also checks what happens to the *next* event.

## Research questions

- After a process exits between saving a change and acknowledging it, what evidence is sufficient to resume safely?
- Can an independent reviewer reproduce a decision using only the observations available at that moment?
- Which guarantees should survive replacing a model or disconnecting an adapter?

I welcome small, synthetic counterexamples in [Issues](https://github.com/K2Ra3/ai-architecture-showcase/issues). Include the input sequence, the decision you expected and the result you observed. Please keep real account data and credentials out of examples.
