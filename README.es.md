# ARA 1012 — Atlas de Océanos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Mapea cuencas, corrientes y lugares oceánicos — localmente.

## Qué hace

Mapea datos y lugares oceánicos: cinco cuencas con área, profundidad, corrientes y lugares notables, buscable sin conexión.

![print](assets/print.png)

## Ejemplo de la demo

```bash
./bin/ara1012 demo
./bin/ara1012 atlas exemplo/atlas.json
```

```json
{
  "agente": "ara1012",
  "resumo": {"total": 5, "areaTotal": 376.7, "maisProfunda": "Pacific"}
}
```

## Gráfico generado por el propio código

![grafico](assets/grafico.svg)

```bash
./bin/ara1012 grafico assets/grafico.svg
```

## Cómo ejecutar

```bash
./bin/ara1012 serve   # http://127.0.0.1:10120
./bin/ara1012 --version
```

Idioma: Python (standard library only, zero dependencies). The web interface is complete in English, Portuguese and Spanish, with a visible EN/PT/ES selector, saved preference (localStorage) and English by default.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1012","porta":10120}`
- `GET /api/demo`
- `POST /api/atlas` (see `exemplo/atlas.json`)

## Pruebas

```bash
make check
```

Tests cover the core logic, the deterministic chart, the three interface languages (same i18n keys in EN/PT/ES, selector, saved preference) and the three linked READMEs.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1`, usa solo la biblioteca estándar, sin red externa, CDN ni telemetría, y los datos de la demo son ficticios y fijos (fecha de referencia 2026-12-17).

## Límites honestos

Atlas educativo con valores de referencia redondeados; no sirve para navegación ni decisiones oceanográficas oficiales.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
