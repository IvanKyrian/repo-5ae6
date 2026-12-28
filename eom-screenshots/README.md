# Capturas de fin de mes

Genera las capturas y tablas de cierre: wallets en DeBank, exchange rates, SNX, stXTZ, staking de GRAM y NEAR, y las páginas que se listen en `config.json` (Jupiter, Lighter, Merkl).

**Este repo es público.** Las direcciones y enlaces de cada wallet van en `config.json`, que git ignora. No lo subas. El formato está en `config.example.json`.

## Requisitos

- Node con `playwright` y Chromium. Python 3 con `python-pptx`, `pillow`, `numpy` y `pycryptodome`.
- `config.json` en esta carpeta.
- Salida a internet a los dominios que usan los scripts.

## Uso

DeBank y las webs enseñan datos en vivo: las capturas se lanzan a las 14:00 de Londres del último día del mes. Las horas de los comandos van en UTC.

```bash
mkdir -p out/debank out/rates out/pos
```

A las 14:00, en paralelo (algo más de un minuto):

```bash
node debank_capture.js out/debank & node rates_capture.js out/rates & node positions_capture.js out/pos & node pages_capture.js out/pos & wait
```

Justo después, los valores en el bloque de las 14:00. La segunda fecha de `stake_at.py` es el cierre anterior:

```bash
python3 rates_at.py 2026-12-31T14:00:00 out/rates.json
```

```bash
python3 stake_at.py 2026-12-31T14:00:00 2026-11-30T14:00:00 out/stake.json
```

Y las presentaciones:

```bash
python3 debank_deck.py out/debank out/debank.pptx "31 Dec 2026, 14:00 London"
```

```bash
python3 rates_deck.py out/rates.json out/rates out/rates.pptx "31 Dec 2026, 14:00 London"
```

```bash
python3 positions_deck.py out/stake.json out/pos out/positions.pptx "31 Dec 2026, 14:00 London" "2026-12-31 14:00"
```

`check_rewards.py` lista lo pendiente en Merkl y el rFLR de SparkDEX, para compararlo con DeBank.

## A tener en cuenta

- `rates_at.py` hay que lanzarlo el mismo día: ONyc y kHYPE se leen en el momento, porque sus nodos no dan valores pasados. La tabla anota la hora real de lectura.
- La captura de SNX solo entrega la dirección pública a la web. No firma nada.
- Lo que pide login o bloquea navegadores automáticos sigue siendo manual. NEAR sale en tabla, sin captura.
