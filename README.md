<p align="center"><img src="assets/logo.svg" width="120" alt="ara1674 logo"></p>

# ara1674 — Seed Bank Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Seed saving, viability and germination planner — local, private, trilingual.

## What it does

Local-first seed saving, viability and germination planner. Dark premium dashboard with a seed packet drawer hero, trilingual EN/PT/ES interface (English by default, choice saved), zero dependencies, standard library only.

- Records: **Packets** × **Germination (%)**, with totals, average, top record and share.
- Built-in calculator: **Adjusted viability (%)** (%).
- Deterministic offline demo (fictional data, reference date 2026-12-18).

![print](assets/print.png)

![chart](assets/grafico.svg)

## Quick start

```sh
make check
make demo
make serve
```

Open http://127.0.0.1:16740 after `make serve`. CLI: `demo`, `analyze exemplo/items.json`, `grafico [path]`, `serve`, `--version`, `--lang en|pt|es`.

## Example (real demo output)

```json
{
  "agent": "ara1674",
  "name": "Seed Bank Planner",
  "reference_date": "2026-12-18",
  "items": [
    {
      "name": "Tomato 'heirloom'",
      "value": 24,
      "secondary": 88
    },
    {
      "name": "Common bean",
      "value": 31,
      "secondary": 92
    },
    {
      "name": "Maize landrace",
      "value": 18,
      "secondary": 81
    },
    {
      "name": "Pumpkin",
      "value": 12,
      "secondary": 85
    },
    {
      "name": "Lettuce mix",
      "value": 27,
      "secondary": 76
    },
    {
      "name": "Native wildflower",
      "value": 40,
      "secondary": 64
    }
  ],
  "summary": {
    "agent": "ara1674",
    "count": 6,
    "total": 152,
    "average": 25.33,
    "top": "Native wildflower",
    "top_value": 40,
    "top_share_pct": 26.3,
    "secondary_average": 81.0,
    "reference_date": "2026-12-18"
  }
}
```

## API

`GET /api/health`, `GET /api/demo`, `POST /api/analyze` with `{"items":[{"name":"x","value":1,"secondary":2}]}`.

## Tests

`make check` runs the full test suite (including trilingual checks), regenerates the chart and diffs it, and runs demo + analyze on the example.

## Privacy

Runs only on 127.0.0.1. No cloud, no telemetry, no external requests; your data never leaves this machine.

## Honest limits

Always run a small germination test before sowing a whole lot; storage conditions change viability fast.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
