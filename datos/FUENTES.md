# Fuentes de los datos

Todos los archivos de esta carpeta provienen de fuentes públicas o fueron generados para el curso. Si usas estos datos, cita la fuente original.

| Archivo | Contenido | Frecuencia | Fuente |
|---|---|---|---|
| `tarjetas_credito_mensual.csv` | Número de tarjetas de crédito en circulación en México | Mensual, 2011-12 a 2023-10 | Comisión Nacional Bancaria y de Valores (CNBV), portafolio de información |
| `tarjetas_sofomes_bimestral.csv` | Número de tarjetas de crédito emitidas por SOFOMES | Bimestral, 2011-06 a 2024-04 | CNBV, reporte regulatorio R01 (portafolio de información) |
| `remesas_mensual.csv` | Ingresos por remesas, millones de dólares | Mensual, 1995-01 a 2024-03 | Banco de México, vía [DataMéxico](https://www.economia.gob.mx/datamexico/) |
| `banxico_mensual.csv` | INPC, INPC subyacente, tipo de cambio FIX, IGAE, e inflación y crecimiento anuales calculados a partir de ellos | Mensual, 2019-05 a 2024-09 | Banco de México, [SIE](https://www.banxico.org.mx/SieInternet/) (series SP1, SP74625, SF17908 y SR17693) |
| `paises_latam.csv` | PIB per cápita, CO₂ por PIB, intensidad energética, % de energía renovable y apertura comercial de 19 países | Anual, 2000-2020 | Base del curso compilada a partir de indicadores internacionales de desarrollo (tipo Banco Mundial, WDI) |
| `clientes_tarjeta_sintetico.csv` | Clientes ficticios con sexo, edad, ingreso y si tienen tarjeta | Corte transversal | **Datos sintéticos** generados para el curso; no corresponden a personas reales |

Los precios de acciones e índices **no se incluyen**: los notebooks los descargan de Yahoo Finance al ejecutarse (sus términos de uso no permiten redistribuirlos).

## `banxico_mensual.csv` sin token

Esta copia permite ejecutar los notebooks sin un token de la API de Banxico. Con tu propio token puedes descargar las series actualizadas con `utilidades.descargar_banxico` (ver README).

## Carpeta `proyecto/`

Series para el [proyecto integrador](../practicas/proyecto_integrador.md), descargadas en junio de 2024.

**Banco de Información Económica (BIE) del INEGI.** Archivos con 4 renglones de encabezado y los periodos en formato `AAAA/MM`. Se leen con `pd.read_csv(ruta, skiprows=4)`. Los últimos renglones son notas al pie ("Fuentes: …"); se eliminan quedándose con los periodos válidos, por ejemplo `df[df["Periodos"].str.match(r"\d{4}/\d{2}")]`.

| Archivo | Indicador |
|---|---|
| `inpc_variacion_porcentual.csv` | Inflación anual del INPC (general, subyacente y no subyacente) |
| `confianza_empresarial_manufacturas.csv`, `_comercio.csv`, `_construccion.csv` | Indicadores de confianza empresarial |
| `industria_manufacturera_personal_ocupado.csv`, `_horas_trabajadas.csv`, `_remuneraciones.csv` | Encuesta Mensual de la Industria Manufacturera (EMIM) |
| `igple_personal_ocupado.csv`, `igple_horas_trabajadas.csv` | Indicador Global de Productividad Laboral de la Economía |
| `igremse.csv` | Índice Global de Remuneraciones Medias Reales de los Sectores Económicos |
| `pedidos_manufactureros.csv` | Indicador de pedidos manufactureros |
| `servicios_privados_ingresos.csv` | Ingresos por la prestación de servicios privados no financieros |
| `pibt_2.csv` | PIB trimestral (formato ancho: un renglón por concepto, una columna por trimestre) |

**DataMéxico (Secretaría de Economía, con datos de INEGI, Banxico, IMSS, INFONAVIT y otras fuentes).** Archivos CSV con encabezado normal.

| Archivo | Indicador |
|---|---|
| `remesas_mensual.csv` | Remesas mensuales (monto y número de operaciones) |
| `ied_trimestral.csv` | Flujo trimestral de inversión extranjera directa |
| `producto_interno_bruto_trimestral.csv` | PIB trimestral por sector |
| `comercio_internacional_neto.csv` | Comercio internacional neto |
| `poblacion_economicamente_activa.csv` | Población económicamente activa |
| `empresas_aportaciones_vivienda_bimestral.csv` | Empresas que registraron aportaciones a la subcuenta de vivienda |

**Índices de INEGI en Excel:** `cp_indice.xlsx`, `cp_var_mensual.xlsx` (Indicador Mensual del Consumo Privado en el Mercado Interior) e `ivf_indice.xlsx`, `ivf_var_mensual.xlsx`, `ivf_var_anual.xlsx` (Indicador Mensual de la Actividad Industrial). Series desestacionalizadas, base 2018 = 100, con los años en columnas.

Términos de uso: [INEGI](https://www.inegi.org.mx/inegi/terminos.html), [Banxico](https://www.banxico.org.mx/footer-es/aviso-legal.html), [DataMéxico](https://www.economia.gob.mx/datamexico/).
