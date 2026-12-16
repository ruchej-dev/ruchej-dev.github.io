### Hi, I'm Aleksandr 👋

I build **local-first software**: native Rust tools and an Android step tracker. No accounts, no
telemetry — your data stays on your device, and nothing is deleted or renamed without an explicit
action.

[![Telegram](https://img.shields.io/badge/Telegram-%40ruchej__dev-26A5E4?logo=telegram&logoColor=white)](https://t.me/ruchej_dev)
[![Sponsor](https://img.shields.io/badge/Sponsor-ruchej--dev-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/ruchej-dev)

## Shipped

**[Stopokhod / Стопоход](https://github.com/ruchej-dev/stopokhod)** · Android · Kotlin + Jetpack Compose

A private step tracker and activity diary: today's steps, distance and calories, 7- and 30-day
reports, home-screen widgets, Free/Laps workouts with GPS lap measurement and route recording.
Recorded routes are filtered and smoothed (Kalman/RTS), can be compared with the raw track and
exported to GPX/KML. No ads, accounts, subscriptions or telemetry; it is free with every feature
available at once. Source-available under the
[Stopokhod Non-Commercial License 1.1](https://github.com/ruchej-dev/stopokhod/blob/main/LICENSE).

- [RuStore](https://www.rustore.ru/catalog/app/com.stopokhod.app)
- [GitHub Releases](https://github.com/ruchej-dev/stopokhod/releases)
- [F-Droid repository](https://ruchej-dev.github.io/stopokhod-fdroid/)
- [Source, docs and privacy notes](https://github.com/ruchej-dev/stopokhod)

## In development

**[photocat](https://github.com/ruchej-dev/photocat)** · Rust · Apache-2.0 · [project page](https://ruchej-dev.github.io/photocat/)

A media-archive cataloguer that runs entirely on your machine: indexing, exact and perceptual
duplicates, semantic search over CLIP embeddings, OCR for documents and screenshots, face clustering,
albums and integrity checks. It shows you a plan first and only touches files when you pass
`--apply`; originals are never modified.

![photocat: the archive after indexing](assets/photocat/main-grid.jpg)

2 230 files / 21 GiB → indexing in 60 s, 2.3 M perceptual-hash comparisons in 0.03 s,
CLIP embeddings at 34 ms per photo.

**[Z3L](https://github.com/ruchej-dev/Z3L)** · Rust · `wgpu` + `egui` · source-available
([Z3L Non-Commercial License 1.0](https://github.com/ruchej-dev/Z3L/blob/main/LICENSE))

A native 3D editor for parametric cabinet furniture: dimensions, panels, materials and hardware in,
a 3D model, an order package and a path-traced render out. Every gesture is a command with a stable
id, so the window, the command line and the tool server edit the same document.

![Z3L: path-traced kitchen render](assets/z3l/kitchen-render.jpg)

Both are works in progress. The code is public, the architecture and the ADRs are written down, and
changes land in small commits — that is deliberate: I'd rather show the process than a polished
screenshot.

## How it's built

📐 [`docs/ARCHITECTURE.md`](https://github.com/ruchej-dev/photocat/blob/main/docs/ARCHITECTURE.md) ·
[`docs/DECISIONS.md`](https://github.com/ruchej-dev/photocat/blob/main/docs/DECISIONS.md) — the ADR log
🤖 [`AGENTS.md`](https://github.com/ruchej-dev/photocat/blob/main/AGENTS.md) — the rules the codebase
is held to

## Older experiments

[eventflow](https://github.com/ruchej-dev/eventflow) — event collection and aggregation service, Python ·
[pulse](https://github.com/ruchej-dev/pulse) — communication platform ·
[vms-prototype](https://github.com/ruchej-dev/vms-prototype) — prototype

## Get updates

Releases, changelogs and "how it's built" notes: **[@ruchej_dev](https://t.me/ruchej_dev)**.

## Support

Everything here is free and stays free. If a tool saves you time: ⭐ star the repo you use, 🐞 report a
bug with a clear repro, or 💰 [sponsor on GitHub](https://github.com/sponsors/ruchej-dev).
