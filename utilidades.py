"""
Funciones de apoyo para los notebooks del curso de Econometría Financiera.

A propósito son pocas y sencillas: leer los archivos de la carpeta `datos/`,
descargar precios de Yahoo Finance, series del Banco de México y noticias
financieras. Todo lo demás (modelos, gráficos, pruebas) se escribe dentro de
cada notebook para que se pueda leer y entender paso a paso.

Sin internet: si una descarga falla, o si se define la variable de entorno
ECONFIN_SIN_CONEXION=1, se usan datos sintéticos (ver sinteticos.py) y se
avisa en pantalla. Así todo el material se puede ejecutar sin conexión.
"""

import os
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import sinteticos

CARPETA_DATOS = Path(__file__).resolve().parent / "datos"
URL_BANXICO = "https://www.banxico.org.mx/SieAPIRest/service/v1/series/{series}/datos/{inicio}/{fin}"
URL_NOTICIAS = ("https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment/"
                "resolve/main/sent_valid.csv")


def sin_conexion():
    """True si se pidió trabajar sin internet con ECONFIN_SIN_CONEXION=1."""
    return os.environ.get("ECONFIN_SIN_CONEXION", "0") == "1"


def _aviso_sintetico(que):
    print(f"⚠️  {que}: se usan datos SINTÉTICOS (simulados). El código funciona igual, "
          "pero los números y gráficos no coinciden con los comentarios del notebook.")


def configurar_graficos():
    """Estilo común para todos los gráficos del curso."""
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.rcParams.update({
        "figure.figsize": (10, 4.5),
        "figure.dpi": 90,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.labelsize": 11,
        "legend.fontsize": 10,
    })


def leer_datos(nombre, **kwargs):
    """Lee un CSV de la carpeta `datos/`. Acepta los mismos argumentos que `pd.read_csv`."""
    return pd.read_csv(CARPETA_DATOS / nombre, **kwargs)


def descargar_yahoo(tickers, inicio, fin=None, intervalo="1d", ajustado=True):
    """
    Descarga precios de cierre de Yahoo Finance.

    Por defecto los precios vienen *ajustados* por dividendos y splits
    (`ajustado=True`), que es lo correcto para calcular rendimientos.

    Parámetros
    ----------
    tickers : str o lista de str. Claves de pizarra tal como aparecen en Yahoo
              (por ejemplo "WALMEX.MX" o "^MXX" para el IPC).
    inicio, fin : fechas "AAAA-MM-DD". `fin` no se incluye.
    intervalo : "1d" diario, "1wk" semanal, "1mo" mensual.
    ajustado : False para el precio de cierre tal como se negoció ese día.

    Regresa un DataFrame con una columna por ticker e índice de fechas.
    Si no hay conexión, regresa precios sintéticos con la misma forma.
    """
    if sin_conexion():
        _aviso_sintetico("Modo sin conexión")
        return sinteticos.precios_sinteticos(tickers, inicio, fin, intervalo, ajustado)
    try:
        import yfinance as yf
        datos = yf.download(tickers, start=inicio, end=fin, interval=intervalo,
                            auto_adjust=ajustado, progress=False)
    except Exception:
        datos = pd.DataFrame()
    if datos.empty:
        _aviso_sintetico("No se pudo descargar de Yahoo Finance (sin internet o límite de descargas)")
        return sinteticos.precios_sinteticos(tickers, inicio, fin, intervalo, ajustado)

    precios = datos["Close"]
    if isinstance(precios, pd.Series):
        precios = precios.to_frame(tickers if isinstance(tickers, str) else tickers[0])
    if not isinstance(tickers, str):
        # Conserva el orden en que se pidieron los tickers (yfinance los ordena alfabéticamente)
        precios = precios[[t for t in tickers if t in precios.columns]]
    precios.columns.name = None
    precios.index = pd.to_datetime(precios.index).tz_localize(None)
    precios.index.name = "fecha"
    return precios.dropna(how="all")


def descargar_noticias_financieras():
    """
    Titulares de noticias financieras en inglés con su sentimiento
    (0 = bajista, 1 = alcista, 2 = neutral), del dataset de Hugging Face
    zeroshot/twitter-financial-news-sentiment (licencia MIT).
    Sin conexión regresa titulares sintéticos con las mismas columnas.
    """
    if not sin_conexion():
        try:
            return pd.read_csv(URL_NOTICIAS)
        except Exception:
            pass
    _aviso_sintetico("No se pudo descargar el dataset de noticias")
    return sinteticos.noticias_sinteticas()


def descargar_banxico(series, inicio, fin=None, token=None):
    """
    Descarga series del Sistema de Información Económica (SIE) de Banxico.

    Parámetros
    ----------
    series : dict {clave_banxico: nombre_columna}, por ejemplo {"SP1": "INPC"}.
    inicio, fin : fechas "AAAA-MM-DD". Si `fin` es None se usa la fecha de hoy.
    token : token personal del SIE. Si no se pasa, se lee de la variable de
            entorno BANXICO_TOKEN. Nunca escribas tu token dentro del notebook.

    El token es gratuito: https://www.banxico.org.mx/SieAPIRest/service/v1/token
    """
    import requests

    token = token or os.environ.get("BANXICO_TOKEN")
    if not token:
        raise RuntimeError(
            "No hay token de Banxico. Genera uno en "
            "https://www.banxico.org.mx/SieAPIRest/service/v1/token y guárdalo en la "
            "variable de entorno BANXICO_TOKEN (ver README)."
        )
    fin = fin or pd.Timestamp.today().strftime("%Y-%m-%d")
    url = URL_BANXICO.format(series=",".join(series), inicio=inicio, fin=fin)
    respuesta = requests.get(url, headers={"Bmx-Token": token}, timeout=30)
    respuesta.raise_for_status()

    columnas = {}
    for serie in respuesta.json()["bmx"]["series"]:
        tabla = pd.DataFrame(serie.get("datos", []))
        if tabla.empty:
            continue
        # Banxico usa comas de miles y "N/E" para datos no disponibles
        valores = pd.to_numeric(tabla["dato"].str.replace(",", ""), errors="coerce")
        fechas = pd.to_datetime(tabla["fecha"], dayfirst=True)
        columnas[series[serie["idSerie"]]] = pd.Series(valores.values, index=fechas)

    resultado = pd.DataFrame(columnas).sort_index()
    resultado.index.name = "fecha"
    return resultado
