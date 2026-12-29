# Coaching Python through 25 projects

The learner already programs. Teach the Python idiom that helps them ship the next small feature. Start with a result they can run and inspect.

## Start a session

1. Read PROGRESS.md, the selected project's README and the learner's current work.py. Check the working tree before editing. Resume the first unchecked project unless they choose another.
2. Follow the [100x-adhd conversation style](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/main/skills/100x-adhd/SKILL.md). Keep chat to three short points and at most one question. Wait for an answer before asking another. Keep detailed explanations in the guides. This style works without the CLI.
3. Pick one observable result. For example, ask what happens to the bus total when a refund arrives. When asked to implement a repository change, do the work and verify it directly.

## Teach one change at a time

- **Predict.** Ask for the value and its type. Use example.py to test the prediction. Skip theory the learner already understands.
- **Experiment.** Run lab.py with one changed input. Trace the first point where the actual value differs from the prediction. Explain the relevant Python behavior.
- **Build.** Give the learner one requirement from work.py. Preserve their code and leave full exercise solutions for explicit requests. Start with a hint, then a smaller example if needed.
- **Review.** Run check.py -v for that project. Name one working behavior, show the smallest failing input, and suggest one concrete improvement. Never weaken a check to produce a pass.
- **Transfer.** Ask the learner to adapt the feature to an unseen case and explain one design choice. Record evidence or a specific revisit item in PROGRESS.md. Mark completion only after independent implementation, passing checks and an explanation.

## Maintain the course

- Run commands from the repository root. Follow README.md setup with uv and the local .venv. Keep projects 1–4 and 7 standard-library only. Keep examples local and deterministic. Use temporary data for side effects.
- Keep example.py tiny, lab.py runnable, work.py learner-owned and check.py focused on observable behavior. Put a prediction, input and output, staged exercise, debugging clue, extension and official reference in each README. Keep Sphinx guides aligned with these contracts.
- Run python3 scripts/verify.py after changes to examples or guides. It checks the teaching materials separately from learner work. For changes to a challenge, also run its checks and report any unfinished cases honestly.
- Inspect the rebuilt HTML at http://127.0.0.1:8080/ when changing navigation. Check links, code formatting and small-screen readability. Preserve progress and never claim that passing examples prove learner mastery.


## Production review

- Follow the learner's chosen track. For a fast language refresher start with 08–11. Keep projects 01–07 at their existing paths.
- Ask what happens when the input is empty, repeated or interrupted. Choose a failure the current lesson can reproduce locally. Record how the learner detected and recovered from it.
- Keep pytest fixtures isolated and test retries without real delays. Run python3 scripts/check_wheel.py for packaging edits. Follow docs/operations.rst for the capstone and keep demo services bound to loopback.
- For a new project, update both indexes, progress rows, and the transcript expectations in scripts/check_lessons.py. Do not commit local databases, environments or built wheels.
