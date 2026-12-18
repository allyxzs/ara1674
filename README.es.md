<p align="center"><img src="assets/logo.svg" width="120" alt="ara1674 logo"></p>

# ara1674 — Planificador de Banco de Semillas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Planificador de conservación, viabilidad y germinación de semillas — local, private, trilingual.

## Qué hace

Planificador de conservación, viabilidad y germinación de semillas local y privado. Panel oscuro premium con héroe «seed packet drawer», interfaz trilingüe EN/PT/ES (inglés por defecto, elección guardada), cero dependencias, solo biblioteca estándar.

- Records: **Packets** × **Germination (%)**, with totals, average, top record and share.
- Built-in calculator: **Adjusted viability (%)** (%).
- Deterministic offline demo (fictional data, reference date 2026-12-18).

![print](assets/print.png)

![chart](assets/grafico.svg)

## Cómo ejecutarlo

```sh
make check
make demo
make serve
```

Abre http://127.0.0.1:16740 tras `make serve`. CLI: `demo`, `analyze exemplo/items.json`, `grafico [ruta]`, `serve`, `--version`, `--lang en|pt|es`.

## Ejemplo (salida real de la demo)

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

`GET /api/health`, `GET /api/demo`, `POST /api/analyze` con `{"items":[{"name":"x","value":1,"secondary":2}]}`.

## Pruebas

`make check` ejecuta todas las pruebas (incluidas las trilingües), regenera el gráfico y verifica el diff, y corre demo + analyze en el ejemplo.

## Privacidad

Funciona solo en 127.0.0.1. Sin nube, sin telemetría, sin peticiones externas; tus datos no salen de esta máquina.

## Límites honestos

Haz siempre una pequeña prueba de germinación antes de sembrar todo el lote; el almacenamiento cambia la viabilidad rápido.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
