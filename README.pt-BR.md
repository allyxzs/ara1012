# ARA 1012 — Atlas de Oceanos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Mapeie bacias, correntes e lugares dos oceanos — localmente.

## O que faz

Mapeia dados e lugares de oceanos: cinco bacias com área, profundidade, correntes e lugares notáveis, pesquisável offline.

![print](assets/print.png)

## Exemplo da demo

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

## Gráfico gerado pelo próprio código

![grafico](assets/grafico.svg)

```bash
./bin/ara1012 grafico assets/grafico.svg
```

## Como rodar

```bash
./bin/ara1012 serve   # http://127.0.0.1:10120
./bin/ara1012 --version
```

Idioma: Python (standard library only, zero dependencies). The web interface is complete in English, Portuguese and Spanish, with a visible EN/PT/ES selector, saved preference (localStorage) and English by default.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1012","porta":10120}`
- `GET /api/demo`
- `POST /api/atlas` (see `exemplo/atlas.json`)

## Testes

```bash
make check
```

Tests cover the core logic, the deterministic chart, the three interface languages (same i18n keys in EN/PT/ES, selector, saved preference) and the three linked READMEs.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1`, usa só a biblioteca padrão, sem rede externa, CDN ou telemetria, e os dados da demo são fictícios e fixos (data de referência 2026-12-17).

## Limites honestos

Atlas educacional com valores de referência arredondados; não serve para navegação nem decisões oceanográficas oficiais.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
