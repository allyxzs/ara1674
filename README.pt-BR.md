<p align="center"><img src="assets/logo.svg" width="120" alt="ara1674 logo"></p>

# ara1674 — Planejador de Banco de Sementes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Planejador de conservação, viabilidade e germinação de sementes — local, private, trilingual.

## O que faz

Planejador de conservação, viabilidade e germinação de sementes local e privado. Dashboard escuro premium com herói “seed packet drawer”, interface trilíngue EN/PT/ES (inglês padrão, escolha salva), zero dependências, só biblioteca padrão.

- Records: **Packets** × **Germination (%)**, with totals, average, top record and share.
- Built-in calculator: **Adjusted viability (%)** (%).
- Deterministic offline demo (fictional data, reference date 2026-12-18).

![print](assets/print.png)

![chart](assets/grafico.svg)

## Como rodar

```sh
make check
make demo
make serve
```

Abra http://127.0.0.1:16740 após `make serve`. CLI: `demo`, `analyze exemplo/items.json`, `grafico [caminho]`, `serve`, `--version`, `--lang en|pt|es`.

## Exemplo (saída real da demo)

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

`GET /api/health`, `GET /api/demo`, `POST /api/analyze` com `{"items":[{"name":"x","value":1,"secondary":2}]}`.

## Testes

`make check` roda todos os testes (incluindo os trilíngues), regenera o gráfico e confere o diff, e executa demo + analyze no exemplo.

## Privacidade

Roda só em 127.0.0.1. Sem nuvem, sem telemetria, sem requisições externas; seus dados não saem desta máquina.

## Limites honestos

Faça sempre um teste pequeno de germinação antes de semear o lote todo; o armazenamento muda a viabilidade rápido.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
