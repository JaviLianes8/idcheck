# idcheck 1.0.0 certification report

## Final certification, 2026-12-10

Runtime and test revision: `c94e0d0d683954f60c1f1e1f5b8d07c39dd5d134`. The release retained all 27 public names, signatures, and defaults from the 0.2.0 baseline. Two regressions were fixed and tested: commands now return 1 without a shutdown diagnostic when stdout has no reader, and integer-only parameters reject objects that are not actual integers without inspecting their user-defined attributes.

| Item | Verdict | Evidence |
| --- | --- | --- |
| 1 | PASS | Compared all 27 public signatures, parameters, defaults and export names against 0.2.0. Changes in rejection behavior are in CHANGELOG. |
| 2 | PASS | All 27 public names resolve exactly once; documentation works from public imports. |
| 3 | PASS | 37 public doctest prompts, three README examples (19 checked expressions), and 13 real CLI examples from README/GUIDE. |
| 4 | PASS | Strict mypy source (11 files) and source plus tests (33 files) exit 0. The installed wheel includes py.typed. |
| 5 | PASS | Explicit typed error and diagnostic checks include unsupported types, numeric bounds, malformed text, UTF-8 and closed streams. |
| 6 | PASS | Full contract suite in the matrix below; independent checks cover all public surfaces, plus 512 independent 128-bit conversion vectors. |
| 7 | PASS | Re-fetched all three pinned references; six RFC 9562 Appendix A examples and three timestamps, Crockford base32, pinned ULID examples, and independent stdlib and bit-slice oracles. |
| 8 | PASS | Installed wheel in fresh external venv; also installed the actual PyPI 0.2.0 wheel and upgraded offline to the 1.0.0 wheel. Both CLI entrypoints verified. |
| 9 | PASS | 20,000 independent seeded cases, five hostile-stream CLI controls; repeated CPU-time comparisons with equivalent text copies at 1–16 MiB found linear scaling in the stable regime. |
| 10 | PASS | Seven supported interpreter builds on the original Windows PC: 4,897 passes and 10 version-conditional skips. The full suite exited 0 on each build. |
| 11 | PASS | Strict Twine, certification badge, absolute README links, honest comparisons and executable examples. |
| 12 | PASS | Dated 1.0.0 section retains stable contract and records the two boundary fixes. |
| 13 | PASS | Production/Stable, 1.0.0, Python 3.10–3.14, MIT, project URLs/keywords and no runtime dependencies. |
| 14 | PASS | Verified 42 tracked sdist blobs byte-for-byte, plus PKG-INFO; recorded digests and sizes matched for 17 wheel RECORD rows. No scratch data. |
| 15 | PASS | Ruff format (40 files), Ruff lint, strict mypy and full pytest exited 0 separately. |
| 16 | PASS | Separate reviewer ran exact API/CLI and 512 oracle vectors, opened all seven retained external environments and verified the installed package and the free-threaded GIL status, audited distribution and mutation logs, and approved items 1–16 and 18–19. |
| 17 | Release route | [PR #3](https://github.com/JaviLianes8/idcheck/pull/3) from release/1.0.0; trace guard, merge and queue tracked by the release record. No manual upload. |
| 18 | PASS | All 18 author mutations were detected by named contract failures (table below); 35 baseline tests passed. |
| 19 | PASS | Five independent QA lenses passed on this revision (details below). |

### Windows matrix

| CPython | Passed | Skipped |
| --- | ---: | ---: |
| 3.10.19 | 699 | 2 |
| 3.11.9 | 699 | 2 |
| 3.12.12 | 699 | 2 |
| 3.13.2 | 699 | 2 |
| 3.13.17 | 699 | 2 |
| 3.14.2 | 701 | 0 |
| 3.14.2 (free-threaded) | 701 | 0 |

The two extra standard-library UUIDv6/v7 reference checks require CPython 3.14. Earlier versions still run the unconditional RFC Appendix A timestamp and v7 conversion contracts. Distribution and pinned-source checks ran on every build; no interpreter was omitted.

### Distribution

- Independently built and tested wheel SHA-256: `8929f5b7e4d7c33893cb8443851f58762ed310c1937ad07aa4bc9ae5ebccf2c1`.
- Independently built and tested sdist SHA-256: `73e1d9e27ef3279fbb257662fe01a4ca32e6ea9f5f859cbad6373166049bd588`.
- Native matrix wheel SHA-256: `befa70cc501563a123943f633ab38e24951ffbbf539d069ce3f8d821be1aacfa`.
- Native matrix sdist SHA-256: `2b967433acf02755f10459a57c7b08a18a625944f52795bc062ba01a4e6b1087`.
- Both pairs passed strict Twine (exit 0). All 17 wheel members and 43 sdist members had identical names and uncompressed bytes across the two builds; compression differed.
- Actual 0.2.0 PyPI wheel SHA-256: `b71c757a7640000e14b85ed2b63513d07006adfc4493223fdc37e565738e65d9`.
- Native external checks covered clean and upgraded installs, package origin, pip check, both launchers, all four commands, and 12 real closed-pipe subprocesses after installation.

### QA lenses

| Lens | Verdict | Evidence |
| --- | --- | --- |
| A | PASS | 27 signatures and exports, 37 doctests, three README blocks, 13 CLI examples, and seven real closed pipes with seven successful controls. |
| B | PASS | Six RFC vectors and three timestamps, 256 variant/version combinations and 2,048 filters, 28 tick boundaries, 133 ULID bit-oracle vectors and 12 datetime bounds; 92 integer-contract controls. |
| C | PASS | 20,000 independent cases, 23 numeric type/subclass checks, eight closed output streams, four input EOFs, one propagated ENOSPC, and seven repeated scaling batches with a copy control. |
| D | PASS | Real clean install and PyPI upgrade, strict distribution inspection, closed-pipe checks, and independent audit of matrix logs for all detected Windows interpreters. |
| E | PASS | 555 tests passed before and after the blind round; all 12 deliberately altered contracts were caught. |

### Author mutation round

Each mutation was inserted alone. Every named assertion failed normally (pytest exit 1), with no collection errors. Original source was restored between cases.

| ID | Deliberate change | Test that caught it |
| --- | --- | --- |
| M01 | wrong UUID hyphen | `tests/test_cli.py::test_validate_reports_each_identifier_and_passes` |
| M02 | reversed UUID leniency | `tests/test_cli.py::test_validate_reads_stdin_and_fails_on_any_invalid` |
| M03 | wrong RFC variant boundary | `tests/test_contract.py::test_rfc_vectors_validate_with_their_version` |
| M04 | wrong UUID version bits | `tests/test_cli.py::test_inspect_prints_json_lines` |
| M05 | skip UUID version check | `tests/test_cli.py::test_validate_lenient_and_version` |
| M06 | skip required RFC variant | `tests/test_cli.py::test_validate_lenient_and_version` |
| M07 | reject maximal ULID | `tests/test_contract.py::test_ulid_spec_example_and_maximum` |
| M08 | accept Unicode case folding | `tests/test_ulid_more.py::test_explain_names_the_problem` |
| M09 | wrong Crockford alias | `tests/test_ulid_more.py::test_strict_rejects_crockford_aliases_lenient_reads_them` |
| M10 | permit forged ULID integer class | `tests/test_boundary_robustness.py::test_integer_options_check_real_type_without_inspecting_input` |
| M11 | permit forged UUID version class | `tests/test_boundary_robustness.py::test_integer_options_check_real_type_without_inspecting_input` |
| M12 | skip flush for validation | `tests/test_boundary_robustness.py::test_broken_stdout_returns_one_without_shutdown_diagnostic[arguments0]` |
| M13 | skip flush for help/version | `tests/test_boundary_robustness.py::test_broken_stdout_returns_one_without_shutdown_diagnostic[arguments1]` |
| M14 | leave broken stdout open after failure | `tests/test_boundary_robustness.py::test_broken_stdout_returns_one_without_shutdown_diagnostic[arguments0]` |
| M15 | reject maximum integer input | `tests/test_ulid_more.py::test_encode_covers_the_full_range_and_rejects_the_rest` |
| M16 | allow monotonic overflow | `tests/test_contract.py::test_ulid_spec_monotonic_sequence_and_overflow` |
| M17 | round fractional ticks instead of flooring | `tests/test_precision.py::test_fractional_ticks_floor_on_both_sides_of_the_unix_epoch` |
| M18 | encode with wrong radix width | `tests/test_ulid_more.py::test_encode_covers_the_full_range_and_rejects_the_rest` |
