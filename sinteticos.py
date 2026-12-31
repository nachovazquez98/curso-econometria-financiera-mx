"""
Datos sintéticos para trabajar sin conexión a internet.

Cuando Yahoo Finance o Hugging Face no están disponibles (o se activa el modo
sin conexión con la variable de entorno ECONFIN_SIN_CONEXION=1), los notebooks
y el laboratorio usan estas series simuladas. No son datos reales: imitan los
hechos estilizados de los mercados para que todo el código se pueda ejecutar.

Cómo se construyen los precios
------------------------------
- Un factor **global** (similar al S&P 500) con volatilidad GARCH(1,1) y
  choques t de Student: hay clusters de volatilidad y colas pesadas.
- Un factor **México** (similar al IPC) correlacionado con el global.
- Cada acción = beta × factor México + factor sectorial + ruido propio.
- Un episodio de estrés en febrero-abril de 2020, parecido al del COVID-19.
- NAFTRAC sin ajustar sigue al IPC entre 1000 (cointegrado); la versión
  ajustada acumula el efecto de reinvertir dividendos y deja de estarlo.

Las series son deterministas: el mismo ticker siempre produce los mismos
precios, sin importar el rango de fechas que se pida.
"""

import zlib
from functools import lru_cache

import numpy as np
import pandas as pd

CALENDARIO = pd.bdate_range("1995-01-02", "2030-12-31")

PRECIO_INICIAL = {          # nivel aproximado a inicios de 2019
    "^MXX": 43000, "^GSPC": 2500, "^IXIC": 6600, "NAFTRAC.MX": 43, "MXN=X": 19.5,
    "WALMEX.MX": 52, "AMXB.MX": 14, "GMEXICOB.MX": 50, "GFNORTEO.MX": 105, "FEMSAUBD.MX": 170,
    "ASURB.MX": 300, "GAPB.MX": 180, "OMAB.MX": 100, "CEMEXCPO.MX": 9, "BIMBOA.MX": 40,
}
SECTORES = {
    "aeropuertos": ["ASURB.MX", "GAPB.MX", "OMAB.MX"],
    "financiero": ["GFNORTEO.MX", "GFINBURO.MX", "BBAJIOO.MX", "BOLSAA.MX", "GENTERA.MX", "Q.MX", "REGIONAL.MX"],
    "consumo": ["WALMEX.MX", "FEMSAUBD.MX", "AC.MX", "KOFUBL.MX", "BIMBOA.MX", "GRUMAB.MX", "KIMBERA.MX",
                "CHDRAUIB.MX", "LIVEPOLC-1.MX", "CUERVO.MX", "LABB.MX"],
    "industrial": ["GMEXICOB.MX", "CEMEXCPO.MX", "ORBIA.MX", "ALPEKA.MX", "PE&OLES.MX", "GCARSOA1.MX",
                   "PINFRA.MX", "VESTA.MX", "GMXT.MX"],
}


def _semilla(texto):
    return zlib.crc32(texto.encode())


def _garch(n, rng, omega, alpha, beta, nu=5):
    """Simula choques con varianza condicional GARCH(1,1) y distribución t."""
    z = rng.standard_t(nu, n) / np.sqrt(nu / (nu - 2))
    sigma2 = np.empty(n)
    eps = np.empty(n)
    sigma2[0] = omega / (1 - alpha - beta)
    for t in range(n):
        if t > 0:
            sigma2[t] = omega + alpha * eps[t - 1] ** 2 + beta * sigma2[t - 1]
        eps[t] = np.sqrt(sigma2[t]) * z[t]
    return eps


def _episodio_estres(fechas):
    """Multiplicador de volatilidad y caída en un periodo parecido a marzo de 2020."""
    escala = np.ones(len(fechas))
    caida = np.zeros(len(fechas))
    crisis = (fechas >= "2020-02-24") & (fechas <= "2020-04-30")
    escala[crisis] = 2.8
    caida[(fechas >= "2020-02-24") & (fechas <= "2020-03-23")] = -0.012
    caida[(fechas > "2020-03-23") & (fechas <= "2020-04-30")] = 0.006
    return escala, caida


@lru_cache(maxsize=None)
def _factores():
    rng = np.random.default_rng(2024)
    n = len(CALENDARIO)
    escala, caida = _episodio_estres(CALENDARIO)
    glob = 0.0003 + _garch(n, rng, 1.5e-6, 0.09, 0.89) * escala + caida
    local = _garch(n, rng, 2.0e-6, 0.08, 0.90) * escala
    mexico = 0.00002 + 0.45 * glob + 0.6 * local + 0.6 * caida
    sectores = {s: _garch(n, np.random.default_rng(_semilla(s)), 1.0e-6, 0.05, 0.90) for s in SECTORES}
    return pd.DataFrame({"global": glob, "mexico": mexico, **sectores}, index=CALENDARIO)


@lru_cache(maxsize=None)
def _rendimientos_ticker(ticker):
    f = _factores()
    rng = np.random.default_rng(_semilla(ticker))
    n = len(f)
    if ticker == "^GSPC":
        return f["global"]
    if ticker == "^IXIC":
        return 0.0001 + 1.2 * f["global"] + rng.normal(0, 0.004, n)
    if ticker == "^MXX":
        return f["mexico"]
    if ticker == "MXN=X":
        return -0.35 * f["mexico"] + _garch(n, rng, 1.0e-6, 0.07, 0.90)
    sector = next((s for s, lista in SECTORES.items() if ticker in lista), None)
    beta = rng.uniform(0.6, 1.4)
    deriva = rng.normal(0.0001, 0.0003)
    propio = _garch(n, rng, rng.uniform(4e-6, 1.2e-5), 0.06, 0.90)
    sectorial = 1.3 * f[sector] if sector else 0.0
    return deriva + beta * f["mexico"] + sectorial + propio


def _precio(ticker, ajustado):
    fechas = CALENDARIO
    if ticker == "NAFTRAC.MX":
        ipc = _precio("^MXX", True)
        rng = np.random.default_rng(_semilla(ticker))
        error = np.zeros(len(fechas))            # error de réplica estacionario AR(1)
        for t in range(1, len(fechas)):
            error[t] = 0.9 * error[t - 1] + rng.normal(0, 0.0008)
        precio = ipc / 1000 * np.exp(error)
        if ajustado:
            # Reinvertir dividendos (~2.5% anual, en montos que varían) separa poco a poco
            # al ETF ajustado del índice de precios: deja de estar cointegrado
            dividendos = np.cumsum(0.025 / 252 + rng.normal(0, 0.0015, len(fechas)))
            ancla = fechas.get_indexer([pd.Timestamp("2019-01-02")])[0]
            precio = precio * np.exp(dividendos - dividendos[ancla])
        return pd.Series(precio, index=fechas)
    base = PRECIO_INICIAL.get(ticker, 20 + _semilla(ticker) % 180)
    r = _rendimientos_ticker(ticker)
    log_p = np.cumsum(np.asarray(r, dtype=float))
    ancla = fechas.get_indexer([pd.Timestamp("2019-01-02")])[0]
    return pd.Series(base * np.exp(log_p - log_p[ancla]), index=fechas)


def precios_sinteticos(tickers, inicio, fin=None, intervalo="1d", ajustado=True):
    """Misma forma que la descarga de Yahoo: una columna por ticker, índice de fechas."""
    lista = [tickers] if isinstance(tickers, str) else list(tickers)
    fin = pd.Timestamp(fin) if fin else pd.Timestamp.today().normalize()
    precios = pd.DataFrame({t: _precio(t, ajustado) for t in lista})
    precios = precios[(precios.index >= pd.Timestamp(inicio)) & (precios.index < fin)]
    if intervalo == "1wk":
        precios = precios.resample("W-MON", label="left", closed="left").last()
    elif intervalo == "1mo":
        precios = precios.resample("MS").last()
    precios.index.name = "fecha"
    return precios


def noticias_sinteticas(n=2400, semilla=7):
    """Titulares financieros ficticios en inglés con etiqueta 0 = bajista, 1 = alcista, 2 = neutral."""
    rng = np.random.default_rng(semilla)
    empresas = ["Acme Corp", "Globex", "Initech", "Umbrella", "Stark Industries", "Wayne Enterprises",
                "Hooli", "Vandelay", "Soylent", "Cyberdyne", "Tyrell", "Wonka"]
    bancos = ["Goldman Sachs", "Morgan Stanley", "JPMorgan", "Barclays", "UBS", "Citi"]
    plantillas = {
        1: ["{e} beats earnings estimates", "{e} upgraded to buy at {b}", "{e} shares jump after strong revenue",
            "{e} raises full year guidance", "{b} lifts price target on {e}", "{e} reports record quarterly sales",
            "{e} stock rallies on new contract", "{e} revenue beats as demand grows"],
        0: ["{e} misses revenue estimates", "{e} downgraded to sell by {b}", "{e} cuts outlook amid weak demand",
            "{e} shares fall after profit warning", "{b} slashes price target on {e}", "{e} reports quarterly loss",
            "{e} stock drops on supply problems", "{e} misses as costs rise"],
        2: ["{e} declares quarterly dividend", "{e} to present at {b} investor conference",
            "{e} earnings call transcript", "{e} schedules annual shareholder meeting",
            "Stocks mixed as oil prices hold steady", "Fed minutes due today", "{e} names new chief financial officer",
            "Markets wrap: investors await inflation data", "{e} files quarterly report", "China trade talks continue"],
    }
    etiquetas = rng.choice([2, 1, 0], size=n, p=[0.65, 0.2, 0.15])
    textos = [rng.choice(plantillas[k]).format(e=rng.choice(empresas), b=rng.choice(bancos)) for k in etiquetas]
    return pd.DataFrame({"text": textos, "label": etiquetas})
