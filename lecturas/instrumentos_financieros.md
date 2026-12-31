# Lectura · Instrumentos financieros y mercado de capitales

> Resumen reescrito a partir de las notas *Instrumentos financieros* de la Prof. Ana Lorena Jiménez Preciado (ESE-IPN). Sirve como contexto para los notebooks del Módulo I.

## ¿Qué es un instrumento financiero?

Es un activo que se puede negociar y mediante el cual se transfiere, se conserva o se realiza valor: una acción, un bono, una divisa, una materia prima, un índice, una criptomoneda o un derivado (un contrato cuyo valor depende de otro activo, llamado *subyacente*).

## El mercado de capitales

Es el espacio donde se emiten y negocian instrumentos financieros, ya sea en una **bolsa de valores** o en mercados **extrabursátiles** (*OTC*, *over the counter*), donde dos partes pactan directamente un contrato.

- La bolsa da a las empresas acceso a financiamiento y a los inversionistas la posibilidad de ser dueños de una parte de ellas.
- Los mercados OTC permiten contratos "a la medida", pero son más riesgosos: no hay una cámara de compensación que responda si una de las partes incumple.

## Instrumentos de renta fija

Sus flujos de efectivo futuros (intereses y pago del principal) se conocen desde el inicio y están respaldados por el patrimonio del emisor, por lo que se consideran de **bajo riesgo**. Ejemplos:

- **Depósitos a plazo**: pagarés y letras.
- **Bonos corporativos**: deuda emitida por empresas.
- **Deuda gubernamental** en México:

| Instrumento | Características principales |
|---|---|
| **CETES** (Certificados de la Tesorería) | El instrumento bursátil de deuda más antiguo del Gobierno Federal. Valor nominal de 10 pesos; plazos de 28, 91, 182 y 364 días aproximadamente. Su tasa se usa como **tasa libre de riesgo**. |
| **BONDES** (Bonos de Desarrollo) | Valor nominal de 100 pesos; plazos múltiplos de 28 días. |
| **BONOS M** (tasa fija) | Valor nominal de 100 pesos; la tasa se fija al emitirse y no cambia. Plazos múltiplos de 182 días. |
| **UDIBONOS** | Denominados en UDIS (Unidades de Inversión), protegen contra la inflación. Valor nominal de 100 UDIS; plazos múltiplos de 182 días. |

## Instrumentos de renta variable

Sus pagos futuros **no se conocen**: dependen del desempeño del emisor, de las expectativas de los inversionistas y de factores externos. No se garantiza la devolución del capital ni un rendimiento.

1. **Acciones**: partes proporcionales del capital de una empresa. El accionista es el último en cobrar si la empresa se liquida.
2. **Fondos de inversión**: carteras diseñadas por bancos o casas de bolsa según el perfil de riesgo del cliente.
3. **Materias primas (*commodities*)**: granos (maíz, trigo, soya), productos agrícolas (café, azúcar, cacao), energéticos (petróleo, gas natural), metales (oro, plata, cobre) y ganado.
4. **Divisas (*Forex*)**: el mercado más grande y líquido del mundo, también muy riesgoso por su alto apalancamiento y por operar fuera de bolsa.
5. **Criptomonedas**: monedas virtuales fuera del control de gobiernos y bancos centrales; su precio depende sobre todo de la especulación.
6. **Índices bursátiles**: miden el comportamiento de un conjunto de emisoras y reflejan el "sentimiento" del mercado. Ejemplos: IPC y FTSE BIVA (México), Bovespa (Brasil), IPSA (Chile), S&P 500, Dow Jones y Nasdaq (EE. UU.), DAX (Alemania), Nikkei 225 (Japón).
7. **ETF (*Exchange Traded Funds*)**: fondos que cotizan en bolsa y **replican** a otro instrumento. Un índice no se puede comprar directamente, pero sí un ETF que lo sigue. Ejemplos: **NAFTRAC** (replica al IPC), **SPY** (S&P 500), **QQQ** (Nasdaq 100).
8. **Bonos convertibles**: bonos que, bajo ciertas condiciones, se pueden cambiar por acciones del emisor.
9. **Participaciones preferentes**: híbridos entre bono y acción; pagan intereses solo si el emisor alcanza cierto nivel de utilidades, a cambio de un mayor rendimiento.

## Tipos de acciones

- **Ordinarias o comunes**: dan derecho a dividendos (después de acreedores y accionistas preferentes) y a voto en las decisiones de la empresa.
- **Preferentes**: tienen prioridad para cobrar dividendos.
- **Sin voto**: dan derechos económicos (dividendos) pero no de voto.

## Tipos de órdenes

| Orden | Cómo funciona | Ejemplo (acción que oscila entre $200 y $210) |
|---|---|---|
| **A mercado** | Se ejecuta de inmediato al mejor precio disponible. | Puedes terminar comprando en $210, el precio más alto del día. |
| **Limitada** | Solo se ejecuta al precio fijado o uno mejor. | Compra limitada a $200: solo se ejecuta si el precio baja a $200. |
| **Stop loss a mercado** | Si el precio cae a un nivel fijado (*stop*), se activa una venta a mercado. Sirve para limitar pérdidas. | Compraste en $200 y fijas el stop en $190: si llega ahí, se vende de inmediato. |
| **Stop loss limitado** | Igual, pero al activarse lanza una venta **limitada** al precio fijado. | Al llegar a $190, se vende solo a $190. |
| **Trailing stop** | El stop se coloca a un porcentaje por debajo del precio y **sube** junto con él, nunca baja. | Con un trailing de 2%, si el precio sube a $215 el stop sube a $210.70. |

## Actividad sugerida: simulador de inversión

Para practicar sin arriesgar dinero se puede usar un simulador bursátil, como el [simulador de Investopedia](https://www.investopedia.com/simulator/). Abre una cuenta, arma un portafolio con algunas de las emisoras de los notebooks y registra semanalmente sus rendimientos para compararlos con el IPC. Antes de comprar, revisa indicadores como la **utilidad por acción** (*EPS*, utilidad neta entre número de acciones) y la razón **precio/utilidad** (*P/E*).
