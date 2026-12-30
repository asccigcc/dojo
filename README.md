# Dojo

A personal coding dojo: a tiny HackerRank/LeetCode for one person, run locally
with Docker. Each day it serves **one warm-up rep and one multi-part problem**
in your chosen language (**Ruby** or **Python**). It checks your code in a
sandboxed runner container for that language, and brings items back on a
spaced-repetition schedule (1, 3, 7, 14, 30 days).

- Rails 8.1, Ruby 3.4.7, SQLite (app data, Solid Queue jobs, Solid Cable broadcasts)
- Hotwire (Turbo + Stimulus), Vite Ruby, Tailwind v4, CodeMirror 6 (Ruby and Python modes), ViewComponent
- A separate, hardened **runner container per language** (`runner-ruby`,
  `runner-python`) behind one HTTP API

## Start it

```sh
docker compose up --build
```

Then open <http://127.0.0.1:3000> and type a username (no password). Pick
**Ruby** or **Python** with the toggle on **Today's practice**; your choice is
remembered. On every boot the web container runs `db:prepare` and
`dojo:import`, so content is always loaded. Data lives in the `dojo_storage`
volume, and `docker compose down -v` wipes it.

### Local development (no Docker)

```sh
bundle install && npm install
runners/python/bin/setup          # Python 3.12+ venv with pytest, in runners/python/.venv
bin/rails db:prepare dojo:import
bin/dev            # Vite + Rails (Solid Queue in Puma) + Ruby runner :9292 + Python runner :9393
```

`bin/dev` starts both runners in **NOT SANDBOXED dev mode**: your code runs as
your own user, with only rlimits and a timeout. There is no read-only
filesystem and no network isolation, and the runners print a warning to say
so.

### Tests and lint

```sh
bundle exec rspec        # app, both runners, browser specs, and every reference answer vs its own check
bin/rubocop
ruby script/smoke_test.rb http://127.0.0.1:3000   # end-to-end against a running app, incl. hostile snippets (Ruby and Python)
```

`bundle exec rspec` needs the Python venv from `runners/python/bin/setup`. It
uses that venv for two things: the Python runner's own pytest suite (wrapped
in `spec/runner_python`), and the Python content checks. Set `DOJO_PYTHON` to
use another interpreter that has pytest installed. If the venv is missing,
those specs fail with a message saying how to create it; they are not
skipped.

The Python runner's tests can also be run directly:
`cd runners/python && .venv/bin/python -m pytest tests`.

### Browser (system) specs

`spec/system` drives a real headless Chrome through Capybara + Cuprite. Cuprite
uses the Chrome DevTools Protocol, so there is no chromedriver or Selenium.
The specs run as part of `bundle exec rspec`, or on their own:

```sh
bundle exec rspec spec/system
HEADFUL=1 bundle exec rspec spec/system   # watch the browser
```

**Prerequisite:** Google Chrome or Chromium installed. Ferrum finds
`/Applications/Google Chrome.app` on macOS, and `google-chrome`/`chromium` on
Linux. Set `BROWSER_PATH=/path/to/chrome` to use another binary.

The specs are hermetic, so no runner is needed:
- A scripted runner double decides pass or fail from the code typed in.
  Problems pass when the code contains `solved`. Warm-ups pass with exactly
  `WORDS.tally` (Ruby) or `Counter(WORDS)` (Python).
- Jobs run inline.
- Action Cable uses the in-process `async` adapter, so Turbo Stream
  broadcasts really reach the open page. The specs assert that pages update
  without a reload.

## How practice works

- **Warm-ups** run your code after the language's shared data file. The
  **value of your last expression** is the answer, compared with the expected
  value.
  - **Ruby** has 70 reps in Sets A to G. The data is
    `content/ruby/warmups/data.rb`, and the comparison is `==`. For reps that
    expect an exception, return its class (`(expr rescue $!.class)`).
  - **Python** has 69 reps in Sets A to J: lists and slicing, dicts,
    collections, sets, sorting, comprehensions and generators, strings and
    parsing, dataclasses, itertools, and gotchas. The data is
    `content/python/warmups/data.py`, and it is loaded fresh for every run,
    so mutating it is safe.
    - The comparison is `==` **plus the same numeric types**: `3` is not
      `3.0` and `True` is not `1`, because `//` vs `/` and `round()` are
      what the gotcha reps teach. Containers compare element by element, and
      a `Counter` or `defaultdict` compares as a dict.
    - End your answer with an expression, not an assignment.
- **Problems** (10 per language, four parts each) show one part at a time.
  Run checks parts 1..N with the problem's test file and `PART=N`: minitest
  for Ruby, pytest for Python. Part N+1 unlocks when part N passes.
- **Solution and interviewer notes** stay locked until you have submitted at
  least once. The server enforces this too.
- **Review ladder:** a full pass (all parts, for problems) moves an item up one
  rung: 1, 3, 7, 14, 30 days. A fail sends it back to the start (due tomorrow).
- **Today** picks per language and per kind:
  1. what you started today and have not passed;
  2. then the most overdue review;
  3. then the next unseen item. Unseen warm-ups rotate across sets.

  Progress in one language never affects the other's picks.
- **Catalog** is grouped by language, then kind, then category.

### Python best practices (lessons)

**Python · Best practices** is a numbered curriculum of 31 lessons. Each one teaches a single guideline, and most cite their official source (a PEP, the Python docs, or the pytest docs). The groups are:
- **Style:** PEP 8 naming, layout, line length, and imports; PEP 20; PEP 257; PEP 484.
- **Idioms:** truthiness, `enumerate` and `zip`, comprehensions, generators, unpacking, dict helpers, `join`, f-strings, `sorted(key=...)`, and `any`/`all`.
- **Resources and errors:** `with`, EAFP, specific exceptions, not silencing errors, and custom exceptions.
- **Functions and design:** mutable defaults, keyword-only arguments, small functions, dataclasses, `pathlib`, `logging`, the main guard, and the walrus operator.
- **Testing:** pytest idioms.

A lesson page shows the practice, why it matters, the source, and a before → after example. The editor then starts with working but unidiomatic code, and your task is to refactor it.

Run performs **two checks**, and the results panel shows both:
1. **Behavior preserved:** the lesson's pytest tests run against your code.
2. **Practice applied:** the lesson's rules run against your file.
   - These are **ruff** rule codes where ruff has them, such as `N802`, `E501`, `B006`, `E722`, `SIM115`, `UP032`, `PTH118`, and `T201`.
   - The rest are small **AST checks** in `runners/python/harness/practice_checks.py`, such as `uses_with`, `no_range_len`, `uses_dataclass`, `main_guard`, and `max_statements:6`.
   - Each failed rule shows the lesson's own explanation.

The practice check runs first, in the sandbox. It only parses your file and never executes it, so code that rewrites itself on import cannot fool it. A pass on both checks moves the lesson up the review ladder, like a warm-up. The next lesson in order appears on Today as a third card.

## Adding exercises

Content is versioned under `content/<language>/` and loaded by
`bin/rails dojo:import`. The import is an idempotent upsert by slug, which
also runs from `db:seed` and on every container boot. It never deletes
exercises, because that would delete your history. Slugs must be unique
across languages, so Python slugs start with `python-`.

**A warm-up rep:** `content/<language>/warmups/<set>-<category>/<rep>.yml`

```yaml
slug: python-warmup-a08     # unique across languages, URL-safe
rep: A8
set: A
category: lists-and-slicing # new categories need a label under categories.<language> in config/locales/en.yml
position: 8                 # catalog order within the language
title: "A8 · Rotate a list"
prompt: "Rotate `NUMS` left by 2 with slices."
returns: "Return the rotated list."   # optional: exact shape to return
setup: "k = 2"                         # optional: extra prelude after the data file
note: "Optional explanation, shown with the solution."
expected: "[8, 1, 9, 2, 5, 3]"         # an expression in the same language
answer: "NUMS[k:] + NUMS[:k]"          # reference answer
```

For Python, `expected` can use `Counter`, `defaultdict`, `deque`,
`OrderedDict`, `collections`, `dataclasses`, and `math` without importing
them. Answers must do their own imports.

**A problem:** `content/<language>/problems/NN-slug/`

| File | Ruby | Python |
|---|---|---|
| `meta.yml` | `slug`, `title`, `category`, `position`, `code_path` (`work/10_foo.rb`), `test_path` (`tests/10_foo_test.rb`) | same keys; `code_path: work/foo.py`, `test_path: tests/test_foo.py` |
| `problem.md` | `# Title`, intro, `## Part 1 ...` … `## Part N ...`, `## Interviewer notes ...` | same |
| test file | `test.rb`: minitest; `require_relative "test_helper"`, `load_target "10_foo"`, `part n` in later tests | `test.py`: pytest; `from dojo_helper import part` first (it puts `work/` on the path), then `from foo import Foo`; call `part(n)` in later tests |
| solution | `solution.rb` (must pass every part) | `solution.py` |
| starter | `starter.rb` | `starter.py` (must import cleanly and fail part 1) |

The shared helpers are `content/ruby/problems/test_helper.rb` and
`content/python/problems/dojo_helper.py`.

**A best-practice lesson (Python):** `content/python/lessons/NN-slug/`

| File | Purpose |
|---|---|
| `meta.yml` | `slug` (`python-lesson-NN-...`), `title` (`"NN · ..."`), `category` (`style` / `idioms` / `errors` / `design` / `testing`), `position` (curriculum order), and `practice:` (see below) |
| `lesson.md` | **The practice**, **Why**, **Source** (cite only what you are sure of), `## Before → after`, `## Your exercise` |
| `starter.py` | working but unidiomatic code; must pass `test.py` and fail the practice rules |
| `solution.py` | the refactored reference; must pass both |
| `test.py` | pytest behavior tests: `from dojo_helper import part` first, then `from practice import ...` (the learner's file is `work/practice.py`) |

```yaml
practice:
  ruff: [B006]                 # ruff rule codes (verify they exist: `ruff rule B006`)
  preview: false               # true if any selected rule is preview-only (e.g. E225, E231, E302, E303)
  line_length: 79              # optional, for E501
  ast: [uses_with, "max_statements:6"]   # checks from runners/python/harness/practice_checks.py
  explain:                     # friendly message per rule or check, shown in the results panel
    B006: "Default to None and create the list inside."
```

To add a new AST check, register it with `@check("name")` in `practice_checks.py`, and add a bad/good case to
`runners/python/tests/test_practice_checks.py`. `spec/content/reference_solutions_spec.rb`
proves, for every lesson, that the solution passes both checks and the starter fails the practice check while keeping its behavior. Set `starter_passes_behavior: false` in `meta.yml` only when that cannot hold.

`spec/content/reference_solutions_spec.rb` runs every reference answer and
solution, in both languages, through that language's real runner harness. It
also checks that every starter loads and fails part 1. Run
`bundle exec rspec spec/content` after adding content.

## Adding a language

The web app never runs learner code. It posts to the runner at
`RUNNER_<LANGUAGE>_URL` (see `config/runners.yml`), and every runner speaks the same API:

```
POST /run   {"mode": "<test mode>"|"expression", "files": {"path": "..."}, "entry": "tests/<test file>",
             "env": {"PART": "2"}, "timeout_s": 5}
200         {"status": "passed"|"failed"|"error"|"timeout", "stdout", "stderr", "duration_ms",
             "tests": {"runs", "assertions", "failures", "errors", "skips"}, "failures": [{"name", "message", "location"}]}
GET /health {"status": "ok", "language": "<key>", "sandboxed": true}
```

Ruby's test mode is `minitest`. Python's is `pytest`, and Python reports
`assertions: 0` because pytest does not count assertions.

`runners/python` is the template for a new language:
- a stdlib HTTP server;
- a launcher that applies rlimits and then `exec`s the run;
- a test-framework plugin that writes a JSON verdict;
- an expression harness.

To add a language:
1. Add it to `app/models/language.rb` (extension, test mode, helper file
   name) and to `config/locales/en.yml` (`languages:`, `categories:`).
2. Create `runners/<language>/` serving the API above, with its own Dockerfile.
3. Add a `runner-<language>` service to `compose.yaml`, copying the hardening
   block. Then set `RUNNER_<LANGUAGE>_URL` on `web` and add the language to
   `config/runners.yml`.
4. Add a syntax mode to `LANGUAGES` in `app/frontend/controllers/editor_controller.js`.
5. Add content under `content/<language>/`, plus a local runner for the
   content spec in `spec/support`.

## Security model, and its limits

Learner code runs only in the runner containers, never in the Rails process.
Both runners use the same process model. Each run:
- gets a fresh temp dir on a size-capped tmpfs, deleted afterwards;
- is spawned in its own **process group/session** with a scrubbed
  environment: `PART`, `PATH`, `HOME`, `TMPDIR`, `LANG`, and the result path,
  plus `PYTHONPATH`, `PYTHONHASHSEED`, and `PYTHONDONTWRITEBYTECODE` for
  Python;
- has rlimits: CPU seconds, file size (1 MB), open files, and no core dumps.
  On Linux it also gets address space (`DOJO_MAX_MEMORY_MB`) and process
  count (`DOJO_MAX_PROCS`);
- is **SIGKILLed as a whole group** at the wall-clock timeout (default 5 s,
  max 10 s), which gives `status: "timeout"`;
- has stdout and stderr capped at 64 KB each, with a truncation marker.

Each container adds:
- a non-root user (uid 10001 for Ruby, 10002 for Python);
- a `read_only: true` root FS, with a noexec tmpfs at `/tmp`;
- `cap_drop: [ALL]` and `no-new-privileges`;
- `mem_limit` 512m, `cpus: 1`, and `pids_limit: 128`;
- `init: true`, which reaps orphaned processes;
- no published ports, and an `internal: true` network shared only with `web`,
  so there is no internet access.

**Limits, read these:**
- This is container isolation, not a VM. Runs share the kernel of Docker's
  Linux VM. That is fine for your own practice code. Do not host strangers'
  code with it.
- Inside one runner container, all runs share one uid. A program can:
  - signal other in-flight runs;
  - escape its process group with `setsid` and outlive the timeout, bounded
    by the CPU rlimit, `pids_limit`, and the memory cap;
  - forge its own verdict by writing the result file or patching the test
    framework. That only cheats yourself.
- `RLIMIT_NPROC` counts every process of the runner uid, including the
  server's threads. A fork bomb in one run can therefore briefly make a
  concurrent run in the same language fail.
- `bin/dev` (dev mode) has **none** of the container protections.
- There are no passwords, by design. Anyone who can reach 127.0.0.1:3000 can
  sign in under any name. The port is bound to localhost only.

## Layout

```
app/
  models/        Language (registry), Category (labels), Exercise, Part, Submission, Progress, ReviewSchedule, RunResult
  controllers/   sessions, home (Today), practice_languages, exercises, submissions, solutions
  services/      SubmissionLauncher, SubmissionRun, ProgressRecorder, SubmissionBroadcaster,
                 RunnerClient, Checks::{Warmup,Problem}, Content::{Importer,Library,...}, MarkdownRenderer
  queries/       TodaysPractice, WarmupRotation, Catalog
  facades/       ExercisePage
  components/    ResultsPanel, Parts, RunScope, SolutionGate, SubmissionHistory, ExerciseCard, LanguageToggle, StatusBadge
  frontend/      Vite entrypoint, Tailwind, Stimulus (editor_controller.js mounts CodeMirror), stale-stream guard
content/ruby/    Ruby exercises (converted from the practice kit)
content/python/  Python exercises (problems ported from the kit; Python-specific warm-ups)
runners/ruby/    Ruby runner (Rack + Puma, no Rails)
runners/python/  Python runner (stdlib HTTP server + pytest), with its own pytest suite in tests/
spec/            RSpec, including spec/runner_ruby, spec/runner_python, spec/content, spec/system
```
