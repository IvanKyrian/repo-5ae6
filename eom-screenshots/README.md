# Capturas de fin de mes

Genera las capturas y tablas de cierre: wallets en DeBank, exchange rates, SNX, stXTZ, staking de GRAM y NEAR, Starknet (Ekubo), redeems pendientes de Midas en TAC, CRV sin reclamar, y las páginas que se listen en `config.json` (Jupiter, Merkl, Bitcoin, TAC).

**Este repo es público.** Las direcciones y enlaces de cada wallet van en `config.json`, que git ignora. No lo subas. El formato está en `config.example.json`.

## Requisitos

- Node con `playwright` y Chromium. Python 3 con `python-pptx`, `pillow`, `numpy`, `pycryptodome`, `imagequant` y `pyoxipng`.
- `config.json` en esta carpeta.
- Salida a internet a los dominios que usan los scripts.

## Uso

Un solo comando, lanzado unos minutos antes. Espera a la hora, captura y monta la presentación. Las horas van en UTC; la segunda es la del cierre anterior:

```bash
./run_at.sh 2026-12-31T14:00:00 2026-11-30T14:00:00 out/dic "31 Dec 2026, 14:00 London"
```

1. En el segundo 0: Hyperliquid y Lighter, leídos de sus APIs y con captura de la web unos segundos después (`exact_capture.js`).
2. Justo después: DeBank, exchange rates, SNX, stXTZ, GRAM y las páginas de `config.json`.
3. Al final monta `Class A&B Screenshots.pptx` en la carpeta de salida, y `google.pptx`, la misma presentación por debajo de 7 MB para subirla a Google Slides (`to_google.py`).

Cada script se puede lanzar suelto; la primera línea de cada uno dice cómo. `pages_capture.js` y `debank_capture.js` aceptan una lista de números para repetir solo algunas páginas o wallets.

`check_rewards.py` lista lo pendiente en Merkl y el rFLR de SparkDEX, para compararlo con DeBank.

## A tener en cuenta

- DeBank guarda los datos de cada protocolo y, por defecto, solo los refresca al abrir si tienen más de una hora. `debank_capture.js` baja ese margen a 30 segundos en su propio navegador, espera a que termine y anota la antigüedad en `res.json` (`age`, en segundos). Si algo queda con más de 60 segundos, el log dice `DATOS VIEJOS`.
- No hay que pulsar el botón de actualizar de DeBank: lanza cientos de peticiones por wallet y se atascan.
- Google Slides reduce las imágenes a 2046 px de ancho. Por eso DeBank se captura a esa anchura: así no las reescala.
- Los STRK de Ekubo son los asignados en la campaña; la API no dice si ya se reclamaron.
- TAC: `tac_at.py` lee los eventos del explorador, porque el nodo público puede no responder. Si el último bloque tiene más de una hora, la slide lo dice. La captura es de la transacción que figure en `config.json`: si hay una petición nueva, hay que cambiar ese enlace.
- Morpho Midnight: DeBank enseña lo que se debe a vencimiento, porque es lo único que guarda el contrato. `midnight_at.py` calcula la deuda a la hora del cierre con los préstamos de `config.json` (`midnight.loans`) y su tipo fijo, y falla si no suman lo que devuelve `debt()`: cada renovación o devolución obliga a actualizar esa lista y el `market`. `midnight_deck.py` pone las slides detrás de las de DeBank de esa wallet; con la cifra del PMS y su hora como últimos argumentos añade la conciliación.
- Préstamos a otros fondos: `node loans_capture.js out/dic/loans` captura las transacciones de `config.json` (`loans`) y `python3 loans_deck.py 2026-12-31 out/dic/loans salida.pptx` saca dos slides por préstamo, principal e intereses. Lee on-chain importes, wallets y horas. El tipo y los intereses ya cobrados (`interest_paid`) se ponen a mano: no están en la cadena, hay que tomarlos del contrato. Base: interés simple, días naturales entre 365, contando el día del préstamo y el del cierre. Cada préstamo o devolución nueva hay que añadirla a `txs`.
- Puntos Mellow y Symbiotic: `python3 points_page.py 2026-12-31T14:00:00 out/dic/points salida.html` genera una página HTML con el desglose, la valoración y el cruce con el PMS. Antes hay que copiar las respuestas del periodo anterior en `out/dic/points/prev`, con los mismos nombres que en `live`. La API da los puntos DeFi sin el multiplicador: el script lo aplica solo a los de Mellow. Los totales emitidos, los supuestos y las marcas se ponen a mano en `config.json` (`points`).
- `rates_at.py` hay que lanzarlo el mismo día: ONyc y kHYPE se leen en el momento, porque sus nodos no dan valores pasados. La tabla anota la hora real de lectura.
- La captura de SNX solo entrega la dirección pública a la web. No firma nada.
- Las capturas de DeBank se comprueban al hacerlas (que no quede contenido en blanco) y `check_deck.py` repasa la presentación entera.
- Lo que pide login o bloquea navegadores automáticos sigue siendo manual. NEAR sale en tabla, sin captura.
