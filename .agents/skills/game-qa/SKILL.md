---
name: game-qa
description: Use for reproducing bugs, testing Roblox features, validating multiplayer behavior, reviewing changes, and preventing regressions.
---

# Game QA

## Test levels
- Static: source review, type/lint checks, dependency and schema checks.
- Unit: pure logic and module-level behavior where supported.
- Integration: service interactions, remotes, persistence adapters, UI bindings.
- Runtime: Roblox Studio playtest, including server/client mode for networked features.
- Device: mobile input, UI scaling, memory/performance, and thermal behavior when hardware is available.

## Applicable scenarios
Select scenarios that exercise the changed feature and its dependencies; do not run irrelevant scenarios for a documentation-only or isolated change. Record N/A with a reason when a listed scenario does not apply.
- First join, normal play, respawn, leave/rejoin, second run, and reconnect when lifecycle/state is affected.
- Invalid, malformed, oversized, repeated, and out-of-range remote requests when remotes or client/server boundaries are affected.
- Data save/load failure and shutdown paths when persistence is affected.
- Two-player interactions for shared state and replication when multiplayer state is affected.
- Low-end mobile camera, touch controls, UI scale, and streaming when mobile/player-facing behavior is affected.

## Bug report format
Steps to reproduce; expected result; actual result; environment; logs; severity; suspected owner; fix; regression test.

## Honesty rule
Never label a feature tested if it was only read or statically checked. List each test and its observed outcome. If Studio/MCP is unavailable, mark runtime status NOT RUN.
