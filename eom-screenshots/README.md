# Capturas de fin de mes

Genera las capturas y tablas de cierre: wallets en DeBank, exchange rates, SNX, stXTZ, staking de GRAM y NEAR, y las páginas que se listen en `config.json` (Jupiter, Lighter, Merkl).

**Este repo es público.** Las direcciones y enlaces de cada wallet van en `config.json`, que git ignora. No lo subas. El formato está en `config.example.json`.

## Requisitos

- Node con `playwright` y Chromium. Python 3 con `python-pptx`, `pillow`, `numpy` y `pycryptodome`.
- `config.json` en esta carpeta.
- Salida a internet a los dominios que usan los scripts.

## Uso

Un solo comando, lanzado unos minutos antes. Espera a la hora, captura y monta la presentación. Las horas van en UTC; la segunda es la del cierre anterior:

```bash
./run_at.sh 2026-12-31T14:00:00 2026-11-30T14:00:00 out/dic "31 Dec 2026, 14:00 London"
```

1. En el segundo 0: Hyperliquid y Lighter, leídos de sus APIs y con captura de la web unos segundos después (`exact_capture.js`).
2. Justo después: DeBank, exchange rates, SNX, stXTZ, GRAM y las páginas de `config.json`.
3. Al final monta `Class A&B Screenshots.pptx` en la carpeta de salida. Cada slide lleva su hora real de captura.

Cada script se puede lanzar suelto; la primera línea de cada uno dice cómo. `pages_capture.js` y `debank_capture.js` aceptan una lista de números para repetir solo algunas páginas o wallets.

`check_rewards.py` lista lo pendiente en Merkl y el rFLR de SparkDEX, para compararlo con DeBank.

## A tener en cuenta

- No abras las wallets en DeBank durante la hora anterior. DeBank refresca los protocolos al abrir solo si sus datos son viejos: con 57 minutos lo hizo y con 21 no. La antigüedad sale al pie de cada slide.
- No hay que pulsar el botón de actualizar de DeBank: lanza cientos de peticiones por wallet y se atascan.
- `rates_at.py` hay que lanzarlo el mismo día: ONyc y kHYPE se leen en el momento, porque sus nodos no dan valores pasados. La tabla anota la hora real de lectura.
- La captura de SNX solo entrega la dirección pública a la web. No firma nada.
- Lo que pide login o bloquea navegadores automáticos sigue siendo manual. NEAR sale en tabla, sin captura.
