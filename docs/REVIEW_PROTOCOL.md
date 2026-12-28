# Review protocol

How a pull request to this repository is reviewed before it merges. A merge to `main` that touches `guides/web`
deploys the public site, so the review happens before the merge and its record stays on the pull request.

Adopted 2026-12-28 with the plan `docs/plans/active/2026-12-28_finish_the_guide.md`.

## 1. Who reviews

| Reviewer | What it reads | What it is for |
|---|---|---|
| The five agents in `.claude/agents/` (`prose-pedagogy-reviewer`, `companion-verifier`, `chapter-auditor`, `citation-link-auditor`, `claim-skeptic`) | A chapter with its companion, in the order of `docs/AUTHORING_PLAYBOOK.md` | The repository's own rules, the links, and a first adversarial reading of the mathematics |
| GPT-6.3 Astra (OpenAI) | Every pull request | An independent reading by a model that did not write the change |
| Gemini Carbon (Google) | Every pull request | A second independent reading |

No person reads a pull request before it merges. Each pull request says so. The owner reads afterwards.

The five agents run on the model that wrote the chapter. In June 2026 they passed Chapter 15 with four High findings
in it, one of them a test that could not fail. The two outside models are the answer to that. They do not make a
chapter correct; they make it less likely that a false statement goes live unseen.

## 2. The gate

A pull request merges when items 1 to 5 hold, and not before. Item 6 is checked right after the merge; if it fails,
the fault is repaired at once or the merge is reverted.

1. **Local:** `make check`, `make test-unit`, `make test-integration`, `make script-test`, and `make figures` running
   without error. Where the pull request has a week: that week's tier 3 tests run alone, and the brief's oracle
   script. Where Julia changed: `make test-julia`.
2. **CI on the pull request:** every job green: Validate, Tests, and any job that is added later, such as the one
   that drives the interactive figures.
3. **The five repository agents** have nothing open; `claim-skeptic` has passed before `status: implemented`.
4. **GPT-6.3 Astra and Gemini Carbon** have each finished with status `ok`. A run that ended `partial`, `timeout`,
   `quota` or `error`, or that reports a cut or skipped file, does not count. No other model stands in silently.
5. **Every finding is closed** by a fix, or by a computation or a source that refutes it, written into the pull
   request.
6. **After the merge:** Deploy green, and each changed page and each changed figure or script answers 200 on the
   live site and equals the file that the merged commit builds on this machine.

Items 1, 2, 4 and 5 hold for every pull request, the ones that change only documents included. Item 3 holds where a
chapter or its companion changes. Item 6 holds where the merge touches `guides/web`, because that starts a deploy;
where no single page changes (the scaffold, the sidebar), it is checked on the start page, the chapter list and one
chapter. To undo a publication, a pull request reverts the merged commits; the
deploy then serves the earlier text.

## 3. How the two outside models are asked

- **Route.** Through the wrapper of the owner's tooling hub, never through a raw command line: it stages the files
  read-only, logs the call, and reports a failed or shortened answer as such. Codex runs `gpt-6.3-astra`; the
  Gemini voice runs `Gemini Carbon (High)`. The timeout is 1,800 s per call.
- **Unit.** One chapter with its companion and tests, or one commit's diff with the complete files after the change
  beside it. Gemini takes at most 60,000 characters per file and 100,000 per call. A longer file is staged in parts,
  and a longer unit is split by file into as many calls as it needs. A call that holds the prose without the code
  also gets a numbers file, so that a number in the text can be compared with its computation: one line per number,
  with its name, the value that the companion or a test printed, and the command that printed it. Prose and numbers
  are cut together: a prose part is made smaller until it and the lines of the numbers it quotes fit one call.
- **Independent** means: each model gets the files and the one fixed prompt of Section 4. It sees no summary, none of
  the author's findings and none of the other model's. When one model's findings are fixed before the other model
  reads the unit, the second model reads the corrected files and still sees no finding. The two calls of Section 5
  (a request to refute a finding, a second look at a fix) are not independent readings: they name the finding.
- **What counts.** A call counts when the wrapper exits clean with status `ok`, no file was cut or skipped, and the
  answer begins `PACKET: complete` and ends `REVIEW COMPLETE` (a second look ends `SECOND LOOK COMPLETE`).

## 4. The prompt

Every independent reading uses this text, after one sentence that says what the files of the unit are.

> You are an independent reviewer of a public mathematics guide on reinforcement learning and control theory: an MDX
> book with companion code in Python, JAX and Julia. Its readers are applied mathematicians. You have the files of
> this packet and nothing else: no summary of them, no other reviewer's findings. Read the files yourself and report
> only what you can support.
>
> Look for four kinds of defect in the material under review.
>
> (a) A statement that is false, or that is not proved as stated. Quote the sentence. Then give a counterexample, or
> name the missing hypothesis, or name the step of the proof that fails.
> (b) A number in the text, a table or a figure caption that the code of this packet does not reproduce. Give the
> number, where it stands, and what the code computes instead, or why the number cannot be traced to any code.
> (c) A test that cannot fail when the claim it is meant to check is false: a tautology, a value compared with itself,
> a tolerance so wide that a wrong value passes, an assertion on a quantity the claim does not determine. Name the
> test, and give a concrete wrong implementation or wrong claim under which it still passes.
> (d) A citation that does not support the sentence it is attached to: the wrong work, the wrong result, a wrong
> attribution, or a claim stronger than the source. You cannot open links. Judge from what you know of the cited
> work, and say how sure you are.
>
> How to work:
> - Check the mathematics yourself. Re-derive it. Try small cases and the edge cases: a discount of 1, singular or
>   non-normal matrices, an empty set, the boundary of a region, ties in an argmax, a non-minimal realization, a
>   horizon of 1, an unreachable state.
> - Where a proof is given, follow every step and name the first one that does not follow.
> - Where a test is given, ask what wrong code would still pass it.
> - Do not report style, wording, formatting or taste. Do not praise. Do not repeat a finding.
> - If a category has no finding, write "none found" for it under the table.
>
> Output, in this order and nothing else:
> 1. A first line `PACKET: complete` if you could read every file of the packet in full, or
>    `PACKET: incomplete — <what was cut, truncated or missing>`.
> 2. One Markdown table with the columns
>    `| id | kind (a/b/c/d) | severity (high/medium/low) | where (file, and line or a quoted anchor) | finding | evidence (counterexample, derivation or computation) | confidence (high/medium/low) |`
>    Severity high means a reader would be taught something false or a wrong result would pass the tests; medium means
>    a true statement with a missing hypothesis or a weak test; low means a small inaccuracy.
> 3. A line `NONE FOUND IN:` naming the kinds without a finding.
> 4. A line `FILES READ:` naming every file you read in full.
> 5. A last line `REVIEW COMPLETE`.

## 5. Reconciling

1. A finding is first tested by a computation or at a source. The result decides it in either direction.
2. Where neither decides, the other model is asked to refute the finding.
3. What stays disputed goes to the owner and blocks the merge.
4. A fix to a statement or to a proof gets a second look by the model that raised the finding.
5. A reviewer cannot open links. `citation-link-auditor` opens them, and a finding about a citation is closed only at
   the source.
6. A test that is said to be able to fail is shown to fail on the wrong implementations that its claim excludes (a
   wrong formula, a dropped term, a wrong sign, a wrong index). Each is applied to a scratch copy, and the test must
   fail on its assertion; a crash of the changed code does not count. The record names the mutations. This shows
   that the test rejects those errors. It does not certify the test against every error.

## 6. The record

Each pull request carries a comment with the table of findings by reviewer: the finding, its disposition (fixed,
refuted, disputed) and the evidence or the commit. It names the calls that did not count. It says that no person has
read the pull request.

## 7. Quota

Gemini's quota is shared by every session on the owner's account. Read it before a batch
(`ask_model.py gemini --usage` spends no call) and size the batch to it. When it is used up, merges wait and writing
continues; no other model stands in.
