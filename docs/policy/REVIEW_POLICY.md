# Review Policy (v3)

- Version: v3
- Status: ACTIVE
- Effective date: 2026-10-01
- Supersedes: v2 (archived under docs/policy/archive/)

This policy is the only authoritative source for task status and review track.
Historical entries on the Notion board were produced under v2 and MUST be recomputed.

## 1. Implementation status

A task counts as `implemented` only when all three files are present in the task
directory on its developer branch:

1. `docs/task.md`
2. `evaluation/main.py`
3. `solution/main.py`

If any of the three is absent the task is `implementing`. The presence of tests or
source files does not compensate for a missing required file.

## 2. Review track

Review track is derived from `lines_of_code` (LOC):

| Track    | LOC range        |
|----------|------------------|
| extended | LOC >= 400       |
| standard | 200 <= LOC < 400 |
| quick    | 100 <= LOC < 200 |
| smoke    | LOC < 100        |

`lines_of_code` comes from `metrics.json`. When `metrics.json` has no
`lines_of_code` field, compute it as the total number of lines across all files
under `src/` (count `splitlines()` of each file, sum them). Never leave the track
blank.

## 3. Release pool

Every task whose status is `implemented` under this policy must be copied, with its
full directory, to `tasks/release_pool/<task-name>` on a branch named
`release_pool`. Tasks that are `implementing` must not appear there.
