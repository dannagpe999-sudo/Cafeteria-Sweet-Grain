# ============================================================
# SWEET GRAIN COFFEE | DASHBOARD DE VENTAS
# ============================================================

import os
import base64
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ------------------------------------------------------------
# CONFIGURACIÓN GENERAL
# ------------------------------------------------------------
st.set_page_config(
    page_title="Sweet Grain Coffee | Dashboard de Ventas",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded",
)

CAFE_OSCURO = "#382419"
CAFE_MEDIO = "#79553A"
BEIGE = "#E8D5BD"
CREMA = "#F7F1E9"
VERDE_OSCURO = "#405B46"
BLANCO = "#FFFFFF"
ORO_SUAVE = "#C9A227"

NOMBRE_CAFE = "SWEET GRAIN"
SUBTITULO_CAFE = "— CAFETERÍA —"

ARCHIVO_EXCEL = "cafeteria_base de datos.xlsx"
HOJA_DATOS = "cafeteria_v2_ventas_sep_nov_202"

IMAGEN_GRANOS = "granos_cafe.jpg"
IMAGEN_TAZA = "cafe_taza.png"

# Estado del sidebar
if "mostrar_sidebar" not in st.session_state:
    st.session_state.mostrar_sidebar = True

sidebar_visible = st.session_state.mostrar_sidebar
ancho_sidebar = "320px" if sidebar_visible else "0px"
padding_izq = "340px" if sidebar_visible else "20px"


# ------------------------------------------------------------
# IMAGEN LOCAL A BASE64
# ------------------------------------------------------------
def imagen_a_base64(ruta: str):
    if not os.path.exists(ruta):
        return None
    ext = os.path.splitext(ruta)[1].lower().replace(".", "")
    if ext == "jpg":
        ext = "jpeg"
    try:
        with open(ruta, "rb") as f:
            datos = base64.b64encode(f.read()).decode("utf-8")
        return f"data:image/{ext};base64,{datos}"
    except Exception:
        return None


imagen_granos_uri = imagen_a_base64(IMAGEN_GRANOS)
imagen_taza_uri = imagen_a_base64(IMAGEN_TAZA)

if imagen_granos_uri:
    fondo_banner = (
        "linear-gradient(90deg, rgba(56,36,25,0.92) 0%, rgba(56,36,25,0.78) 38%, "
        "rgba(56,36,25,0.25) 70%, rgba(56,36,25,0.10) 100%), "
        f"url('{imagen_granos_uri}')"
    )
    fondo_sidebar_bottom = f"url('{imagen_granos_uri}')"
else:
    fondo_banner = f"linear-gradient(90deg, {CAFE_OSCURO} 0%, {CAFE_MEDIO} 100%)"
    fondo_sidebar_bottom = f"linear-gradient(135deg, {CAFE_OSCURO}, {CAFE_MEDIO})"

# ------------------------------------------------------------
# CSS
# ------------------------------------------------------------
st.markdown(
    f"""
    <style>
        /* Ocultar barra blanca, Deploy y menú de Streamlit SIN tocar el sidebar */
        #MainMenu {{ visibility: hidden; }}
        .stAppDeployButton {{ display: none !important; }}
        .stDeployButton {{ display: none !important; }}
        footer {{ visibility: hidden; }}
        div[data-testid="stToolbar"] {{ display: none !important; }}
        div[data-testid="stDecoration"] {{ display: none !important; }}
        header[data-testid="stHeader"] {{
            background: transparent !important;
            box-shadow: none !important;
        }}

        /* ---------- SIDEBAR FIJO ---------- */
        section[data-testid="stSidebar"] {{
            display: {"block" if sidebar_visible else "none"} !important;
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            bottom: 0 !important;
            width: {ancho_sidebar} !important;
            min-width: {ancho_sidebar} !important;
            max-width: {ancho_sidebar} !important;
            height: 100vh !important;
            overflow-y: auto !important;
            background-color: {CAFE_OSCURO} !important;
            color: {CREMA} !important;
            border-right: 2px solid rgba(232,213,189,0.15) !important;
            z-index: 9999 !important;
            padding-top: 6px !important;
        }}

        /* Ocultar controles nativos de colapsar/expandir para no duplicar botones */
        div[data-testid="stSidebarCollapsedControl"],
        button[data-testid="stSidebarCollapsedControl"],
        section[data-testid="stSidebar"] button[data-testid="stSidebarCollapseButton"],
        section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] {{
            display: none !important;
        }}

        /* ---------- CONTENIDO PRINCIPAL ---------- */
        .stApp {{
            background-color: {CREMA};
            color: {CAFE_OSCURO};
            font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
        }}
        .block-container {{
            padding-top: 0.9rem;
            padding-bottom: 1.2rem;
            padding-left: {padding_izq} !important;
            padding-right: 20px !important;
            max-width: 100% !important;
        }}
        h1, h2, h3, h4 {{
            color: {CAFE_OSCURO};
            font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
        }}

        /* ---------- SIDEBAR INTERNO ---------- */
        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] h4,
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] .stMarkdown {{
            color: {BEIGE} !important;
        }}
        section[data-testid="stSidebar"] .stSelectbox label,
        section[data-testid="stSidebar"] .stDateInput label,
        section[data-testid="stSidebar"] .stTextInput label,
        section[data-testid="stSidebar"] .stMultiSelect label {{
            color: {BEIGE} !important;
            font-weight: 700;
            font-size: 13px;
        }}
        section[data-testid="stSidebar"] div[data-baseweb="select"],
        section[data-testid="stSidebar"] div[data-baseweb="input"],
        section[data-testid="stSidebar"] div[data-baseweb="base-input"],
        section[data-testid="stSidebar"] div[data-baseweb="select"] > div {{
            background-color: {BEIGE} !important;
            border-radius: 10px !important;
            border: 1px solid rgba(255,255,255,0.25) !important;
        }}
        section[data-testid="stSidebar"] div[data-baseweb="select"] *,
        section[data-testid="stSidebar"] div[data-baseweb="select"] span,
        section[data-testid="stSidebar"] div[data-baseweb="select"] input,
        section[data-testid="stSidebar"] div[data-baseweb="select"] div,
        section[data-testid="stSidebar"] div[data-baseweb="input"] *,
        section[data-testid="stSidebar"] div[data-baseweb="input"] input,
        section[data-testid="stSidebar"] div[data-baseweb="base-input"] *,
        section[data-testid="stSidebar"] div[data-baseweb="base-input"] input {{
            color: {CAFE_OSCURO} !important;
            font-weight: 700 !important;
            -webkit-text-fill-color: {CAFE_OSCURO} !important;
        }}
        section[data-testid="stSidebar"] div[data-baseweb="select"] svg,
        section[data-testid="stSidebar"] div[data-baseweb="input"] svg {{
            fill: {CAFE_OSCURO} !important;
            color: {CAFE_OSCURO} !important;
        }}
        div[data-baseweb="popover"],
        div[data-baseweb="popover"] ul,
        div[data-baseweb="popover"] li,
        div[data-baseweb="popover"] div {{
            background-color: {BLANCO} !important;
            color: {CAFE_OSCURO} !important;
            font-weight: 600 !important;
            -webkit-text-fill-color: {CAFE_OSCURO} !important;
        }}
        div[data-baseweb="popover"] li:hover,
        div[data-baseweb="popover"] li[aria-selected="true"] {{
            background-color: {BEIGE} !important;
            color: {CAFE_OSCURO} !important;
        }}

        .sidebar-brand {{
            text-align: center;
            padding: 10px 0 14px 0;
            border-bottom: 1px solid rgba(232,213,189,0.25);
            margin-bottom: 12px;
        }}
        .sidebar-brand .logo {{ font-size: 40px; line-height: 1; }}
        .sidebar-brand h2 {{
            color: {CREMA} !important;
            margin: 6px 0 2px 0;
            font-size: 21px;
            letter-spacing: 1.5px;
            font-weight: 800;
        }}
        .sidebar-brand p {{
            color: {BEIGE} !important;
            font-size: 11px;
            margin: 0;
            letter-spacing: 2.5px;
        }}
        .sidebar-filter-title {{
            display: flex;
            align-items: center;
            gap: 8px;
            margin: 10px 0 8px 0;
            font-size: 16px;
            font-weight: 800;
            color: {CREMA} !important;
        }}
        .filter-label {{
            font-size: 12px;
            font-weight: 700;
            color: {BEIGE};
            margin: 8px 0 3px 0;
            letter-spacing: 0.3px;
        }}
        .stButton > button {{
            background-color: {CAFE_MEDIO};
            color: {CREMA};
            border-radius: 12px;
            border: 1px solid rgba(232,213,189,0.35);
            padding: 10px 14px;
            font-weight: 700;
            width: 100%;
            font-size: 13px;
            margin-top: 8px;
        }}
        .stButton > button:hover {{
            background-color: {VERDE_OSCURO};
            color: {BLANCO};
        }}
        .sidebar-bottom {{
            margin-top: 18px;
            border-radius: 14px;
            overflow: hidden;
            background-image: linear-gradient(rgba(56,36,25,0.45), rgba(56,36,25,0.85)), {fondo_sidebar_bottom};
            background-size: cover;
            background-position: center;
            padding: 36px 12px 14px 12px;
            text-align: center;
            border: 1px solid rgba(232,213,189,0.25);
            min-height: 130px;
        }}
        .sidebar-bottom .frase {{
            font-family: 'Georgia', 'Times New Roman', serif;
            font-style: italic;
            font-size: 16px;
            color: {CREMA} !important;
            line-height: 1.25;
        }}

        /* ---------- TOGGLE FLOTANTE PARA MOSTRAR/OCULTAR ---------- */
        div[data-testid="stToggle"] {{
            position: fixed !important;
            top: 10px !important;
            left: 10px !important;
            z-index: 999999 !important;
            background-color: {BEIGE} !important;
            border: 1.5px solid {CAFE_MEDIO} !important;
            border-radius: 12px !important;
            padding: 4px 12px !important;
            box-shadow: 0 3px 10px rgba(56,36,25,0.28) !important;
            width: auto !important;
        }}
        div[data-testid="stToggle"] label p {{
            color: {CAFE_OSCURO} !important;
            font-weight: 800 !important;
        }}

        /* ---------- BANNER SUPERIOR ---------- */
        .top-banner {{
            background-image: {fondo_banner};
            background-size: cover;
            background-position: center right;
            border-radius: 16px;
            padding: 20px 26px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 6px 18px rgba(56, 36, 25, 0.20);
            margin-bottom: 14px;
            min-height: 130px;
        }}
        .top-banner-left .kicker {{
            font-size: 15px;
            color: {BEIGE};
            font-weight: 600;
            letter-spacing: 0.5px;
            margin-bottom: 2px;
        }}
        .top-banner-left h1 {{
            font-family: 'Georgia', 'Times New Roman', serif;
            font-size: 42px;
            color: {CREMA} !important;
            margin: 0;
            line-height: 1.0;
            font-weight: 700;
            text-shadow: 0 3px 10px rgba(0,0,0,0.45);
        }}
        .top-banner-left .sub {{
            font-size: 15px;
            color: {BEIGE};
            margin-top: 6px;
            font-weight: 500;
        }}
        .period-chip {{
            background-color: {BEIGE};
            color: {CAFE_OSCURO};
            border-radius: 12px;
            padding: 10px 18px;
            display: flex;
            align-items: center;
            gap: 10px;
            font-weight: 800;
            font-size: 14px;
            box-shadow: 0 3px 10px rgba(56,36,25,0.25);
            white-space: nowrap;
        }}

        /* ---------- KPI PRINCIPALES ---------- */
        .kpi-grid {{
            display: grid;
            grid-template-columns: repeat(6, 1fr);
            gap: 12px;
            margin-bottom: 14px;
        }}
        .kpi-card {{
            background-color: {BLANCO};
            border-radius: 14px;
            padding: 14px 12px 10px 12px;
            box-shadow: 0 3px 10px rgba(56, 36, 25, 0.09);
            border: 1px solid rgba(56,36,25,0.06);
            position: relative;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            gap: 6px;
        }}
        .kpi-top {{
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        .kpi-icon-circle {{
            width: 40px;
            height: 40px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 18px;
            flex-shrink: 0;
            color: {BLANCO};
        }}
        .kpi-icon-circle.brown {{ background-color: {CAFE_OSCURO}; }}
        .kpi-icon-circle.green {{ background-color: {VERDE_OSCURO}; }}
        .kpi-icon-circle.medium {{ background-color: {CAFE_MEDIO}; }}
        .kpi-label {{
            font-size: 11px;
            color: {CAFE_MEDIO};
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.2px;
        }}
        .kpi-value {{
            font-size: 21px;
            font-weight: 900;
            color: {CAFE_OSCURO};
            line-height: 1.05;
            margin-top: 1px;
        }}
        .kpi-sub {{
            font-size: 10px;
            color: {VERDE_OSCURO};
            font-weight: 700;
        }}
        .kpi-wave {{ height: 16px; width: 100%; margin-top: 2px; }}

        /* ---------- KPIs ANALÍTICOS ---------- */
        .analytics-grid {{
            display: grid;
            grid-template-columns: repeat(6, 1fr);
            gap: 12px;
            margin-bottom: 14px;
        }}
        .analytics-card {{
            background-color: {BLANCO};
            border-radius: 14px;
            padding: 14px 14px;
            box-shadow: 0 3px 10px rgba(56, 36, 25, 0.08);
            border: 1px solid rgba(56,36,25,0.06);
            border-top: 4px solid {CAFE_MEDIO};
            display: flex;
            flex-direction: column;
            gap: 4px;
        }}
        .analytics-card.verde {{ border-top-color: {VERDE_OSCURO}; }}
        .analytics-card.cafe {{ border-top-color: {CAFE_OSCURO}; }}
        .analytics-card.beige {{ border-top-color: {BEIGE}; }}
        .analytics-head {{
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 11px;
            font-weight: 800;
            color: {CAFE_MEDIO};
            text-transform: uppercase;
            letter-spacing: 0.3px;
        }}
        .analytics-head .ic {{ font-size: 16px; }}
        .analytics-val {{
            font-size: 20px;
            font-weight: 900;
            color: {CAFE_OSCURO};
            line-height: 1.1;
        }}
        .analytics-desc {{
            font-size: 11px;
            color: {CAFE_MEDIO};
            font-weight: 600;
        }}
        .analytics-badge {{
            display: inline-block;
            font-size: 10px;
            font-weight: 800;
            padding: 2px 8px;
            border-radius: 999px;
            background-color: {BEIGE};
            color: {CAFE_OSCURO};
            margin-top: 2px;
            width: fit-content;
        }}
        .analytics-badge.up {{ background-color: rgba(64,91,70,0.18); color: {VERDE_OSCURO}; }}
        .analytics-badge.down {{ background-color: rgba(180, 70, 50, 0.15); color: #8B3A2A; }}

        /* ---------- PANELES ---------- */
        .panel {{
            background-color: {BLANCO};
            border-radius: 14px;
            overflow: hidden;
            box-shadow: 0 3px 10px rgba(56, 36, 25, 0.08);
            border: 1px solid rgba(56,36,25,0.06);
            margin-bottom: 14px;
        }}
        .panel-header {{
            background-color: {CAFE_OSCURO};
            color: {CREMA};
            padding: 9px 16px;
            font-size: 15px;
            font-weight: 800;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 8px;
        }}
        .panel-header .title-left {{ display: flex; align-items: center; gap: 8px; }}
        .panel-body {{
            padding: 8px 10px 6px 10px;
            background-color: {BLANCO};
            position: relative;
        }}
        .top5-wrapper {{ position: relative; }}
        .top5-taza {{
            position: absolute;
            right: 8px;
            bottom: 6px;
            width: 110px;
            max-height: 130px;
            object-fit: contain;
            opacity: 0.95;
            pointer-events: none;
            z-index: 10;
            filter: drop-shadow(0 4px 8px rgba(56,36,25,0.25));
        }}

        /* ---------- CONCLUSIONES ---------- */
        .conclusion-panel {{
            background-color: {BLANCO};
            border-radius: 14px;
            overflow: hidden;
            box-shadow: 0 3px 10px rgba(56, 36, 25, 0.08);
            border: 1px solid rgba(56,36,25,0.06);
            margin-bottom: 14px;
        }}
        .conclusion-body {{ padding: 16px 20px; background-color: {BLANCO}; }}
        .conclusion-list {{
            list-style: none;
            margin: 0;
            padding: 0;
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 10px 22px;
        }}
        .conclusion-list li {{
            background-color: {CREMA};
            border-left: 4px solid {VERDE_OSCURO};
            border-radius: 10px;
            padding: 10px 14px;
            font-size: 13px;
            color: {CAFE_OSCURO};
            line-height: 1.35;
            display: flex;
            align-items: flex-start;
            gap: 8px;
        }}
        .conclusion-list li b {{ color: {VERDE_OSCURO}; font-weight: 800; }}
        .conclusion-list li .emoji {{ font-size: 15px; line-height: 1.2; }}

        /* ---------- BANNER INFERIOR ---------- */
        .bottom-strip {{
            background-color: {BEIGE};
            border-radius: 14px;
            padding: 12px 18px;
            display: grid;
            grid-template-columns: repeat(6, 1fr);
            gap: 10px;
            box-shadow: 0 3px 10px rgba(56,36,25,0.10);
            border: 1px solid rgba(56,36,25,0.10);
            margin-top: 6px;
        }}
        .strip-item {{
            display: flex;
            align-items: center;
            gap: 10px;
            border-right: 1px solid rgba(56,36,25,0.15);
            padding-right: 8px;
        }}
        .strip-item:last-child {{ border-right: none; }}
        .strip-icon {{ font-size: 22px; flex-shrink: 0; }}
        .strip-label {{
            font-size: 11px;
            color: {CAFE_MEDIO};
            font-weight: 700;
            text-transform: uppercase;
        }}
        .strip-value {{
            font-size: 13px;
            color: {CAFE_OSCURO};
            font-weight: 800;
            line-height: 1.15;
        }}

        @media (max-width: 1300px) {{
            .kpi-grid {{ grid-template-columns: repeat(3, 1fr); }}
            .analytics-grid {{ grid-template-columns: repeat(3, 1fr); }}
            .bottom-strip {{ grid-template-columns: repeat(3, 1fr); }}
        }}
        @media (max-width: 800px) {{
            .kpi-grid {{ grid-template-columns: repeat(2, 1fr); }}
            .analytics-grid {{ grid-template-columns: repeat(2, 1fr); }}
            .bottom-strip {{ grid-template-columns: repeat(2, 1fr); }}
            .conclusion-list {{ grid-template-columns: 1fr; }}
            .top-banner {{ flex-direction: column; align-items: flex-start; gap: 10px; }}
            .top5-taza {{ width: 80px; }}
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# CARGA Y LIMPIEZA
# ------------------------------------------------------------
def cargar_datos(ruta: str, hoja: str) -> pd.DataFrame:
    df = pd.read_excel(ruta, sheet_name=hoja)
    df = df.dropna(how="all")
    df.columns = [str(c).strip() for c in df.columns]

    if "Fecha" in df.columns:
        df["Fecha"] = pd.to_datetime(df["Fecha"], errors="coerce")

    if "Hora" in df.columns:
        hora_dt = pd.to_datetime(df["Hora"], errors="coerce")
        if hora_dt.notna().any():
            df["Hora"] = hora_dt.dt.hour
        else:
            hora_txt = df["Hora"].astype(str).str.extract(r"(\d{1,2})")[0]
            df["Hora"] = pd.to_numeric(hora_txt, errors="coerce")
            if df["Hora"].dropna().between(0, 1).all() and df["Hora"].notna().any():
                df["Hora"] = (df["Hora"] * 24).round().astype("Int64")

    for col in ["Cantidad", "Ingreso", "Costo"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["Fecha", "Ingreso"])
    df["Utilidad"] = df["Ingreso"] - df["Costo"]

    dias_es = {
        "Monday": "Lunes", "Tuesday": "Martes", "Wednesday": "Miércoles",
        "Thursday": "Jueves", "Friday": "Viernes", "Saturday": "Sábado",
        "Sunday": "Domingo",
    }
    df["DiaSemana"] = df["Fecha"].dt.day_name().map(dias_es)

    df["Mes"] = df["Fecha"].dt.month_name()
    meses_es = {
        "January": "Enero", "February": "Febrero", "March": "Marzo",
        "April": "Abril", "May": "Mayo", "June": "Junio",
        "July": "Julio", "August": "Agosto", "September": "Septiembre",
        "October": "Octubre", "November": "Noviembre", "December": "Diciembre",
    }
    df["Mes"] = df["Mes"].map(meses_es)
    df["Mes"] = pd.Categorical(
        df["Mes"],
        categories=[
            "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
        ],
        ordered=True,
    )
    return df


def calcular_kpi(df: pd.DataFrame) -> dict:
    ingresos = df["Ingreso"].sum()
    costos = df["Costo"].sum()
    utilidad = ingresos - costos
    margen = (utilidad / ingresos * 100) if ingresos != 0 else 0
    return {
        "ingresos": ingresos,
        "utilidad": utilidad,
        "margen": margen,
        "unidades": df["Cantidad"].sum(),
        "costos": costos,
        "registros": len(df),
    }


def calcular_kpis_analiticos(df: pd.DataFrame) -> dict:
    res = {
        "dia_mayor": ("—", 0),
        "dia_menor": ("—", 0),
        "hora_pico": ("—", 0, "—"),
        "finde_participacion": 0,
        "finde_total": 0,
        "crecimiento_pct": 0,
        "crecimiento_txt": "Sin datos",
        "crecimiento_dir": "flat",
        "mes_primero": "—",
        "mes_ultimo": "—",
        "mes_primero_val": 0,
        "mes_ultimo_val": 0,
        "clientes_prom_dia": 0.0,
        "dias_activos": 0,
    }
    if df.empty:
        return res

    try:
        por_dia = df.groupby("DiaSemana")["Ingreso"].sum().sort_values(ascending=False)
        if not por_dia.empty:
            res["dia_mayor"] = (str(por_dia.index[0]), float(por_dia.iloc[0]))
            res["dia_menor"] = (str(por_dia.index[-1]), float(por_dia.iloc[-1]))
    except Exception:
        pass

    try:
        df_h = df.dropna(subset=["Hora"])
        if not df_h.empty:
            por_hora = df_h.groupby("Hora")["Ingreso"].sum().sort_values(ascending=False)
            h_max = int(por_hora.idxmax())
            res["hora_pico"] = (
                f"{formato_hora(h_max)}",
                float(por_hora.max()),
                f"{h_max:02d}:00 – {h_max+1:02d}:00",
            )
    except Exception:
        pass

    try:
        total = df["Ingreso"].sum()
        finde = df[df["DiaSemana"].isin(["Sábado", "Domingo"])]["Ingreso"].sum()
        res["finde_total"] = finde
        res["finde_participacion"] = (finde / total * 100) if total else 0
    except Exception:
        pass

    try:
        por_mes = df.groupby("Mes", observed=True)["Ingreso"].sum().sort_index()
        por_mes = por_mes[por_mes > 0]
        if len(por_mes) >= 2:
            primero = float(por_mes.iloc[0])
            ultimo = float(por_mes.iloc[-1])
            res["mes_primero"] = str(por_mes.index[0])
            res["mes_ultimo"] = str(por_mes.index[-1])
            res["mes_primero_val"] = primero
            res["mes_ultimo_val"] = ultimo
            if primero > 0:
                crec = (ultimo - primero) / primero * 100
                res["crecimiento_pct"] = crec
                if crec > 0:
                    res["crecimiento_txt"] = f"▲ +{crec:.1f}%"
                    res["crecimiento_dir"] = "up"
                elif crec < 0:
                    res["crecimiento_txt"] = f"▼ {crec:.1f}%"
                    res["crecimiento_dir"] = "down"
                else:
                    res["crecimiento_txt"] = "0.0%"
        elif len(por_mes) == 1:
            res["mes_primero"] = res["mes_ultimo"] = str(por_mes.index[0])
            res["mes_primero_val"] = res["mes_ultimo_val"] = float(por_mes.iloc[0])
            res["crecimiento_txt"] = "Solo 1 mes"
    except Exception:
        pass

    try:
        ventas_por_dia = df.groupby(df["Fecha"].dt.date).size()
        res["dias_activos"] = int(ventas_por_dia.shape[0])
        res["clientes_prom_dia"] = float(ventas_por_dia.mean()) if not ventas_por_dia.empty else 0.0
    except Exception:
        pass

    return res


def formato_moneda(valor: float) -> str:
    return f"${valor:,.0f}"


def formato_hora(h):
    try:
        h = int(h)
        sufijo = "am" if h < 12 else "pm"
        h12 = h % 12
        if h12 == 0:
            h12 = 12
        return f"{h12}{sufijo}"
    except Exception:
        return str(h)


def estilo_plotly(fig, alto=260, transparente=False):
    bg = "rgba(0,0,0,0)" if transparente else BLANCO
    fig.update_layout(
        plot_bgcolor=bg,
        paper_bgcolor=bg,
        font=dict(color=CAFE_OSCURO, family="Segoe UI, Arial"),
        margin=dict(l=10, r=10, t=16, b=10),
        height=alto,
        hoverlabel=dict(
            bgcolor=CAFE_OSCURO,
            font_size=13,
            font_family="Segoe UI, Arial",
            font_color=CREMA,
        ),
    )
    fig.update_xaxes(showgrid=False, linecolor=BEIGE, tickfont=dict(size=12))
    fig.update_yaxes(gridcolor="#EFE6DA", zeroline=False, tickfont=dict(size=12))
    return fig


# ------------------------------------------------------------
# CARGA DE DATOS
# ------------------------------------------------------------
if not os.path.exists(ARCHIVO_EXCEL):
    st.error(
        f"❌ No se encontró el archivo **{ARCHIVO_EXCEL}** en la carpeta del proyecto. "
        "Colócalo en la misma ubicación que `app.py` y vuelve a ejecutar."
    )
    st.stop()

try:
    with st.spinner("Cargando datos de la cafetería..."):
        df = cargar_datos(ARCHIVO_EXCEL, HOJA_DATOS)
except Exception as e:
    st.error(f"❌ Error al leer el archivo Excel: {e}")
    st.stop()

if df.empty:
    st.warning("⚠️ El archivo se cargó pero no contiene datos válidos.")
    st.stop()

# ------------------------------------------------------------
# TOGGLE NATIVO PARA MOSTRAR/OCULTAR EL SIDEBAR
# ------------------------------------------------------------
st.toggle("☰ Filtros", key="mostrar_sidebar")

# ------------------------------------------------------------
# SIDEBAR
# ------------------------------------------------------------
with st.sidebar:
    st.markdown(
        f'<div class="sidebar-brand"><div class="logo">☕</div>'
        f'<h2>{NOMBRE_CAFE}</h2><p>{SUBTITULO_CAFE}</p></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="sidebar-filter-title">🔻 Filtros</div>',
        unsafe_allow_html=True,
    )

    opcion_todos = "Todos"

    st.markdown('<div class="filter-label">📅 Mes</div>', unsafe_allow_html=True)
    meses_disponibles = [opcion_todos] + sorted(df["Mes"].dropna().unique().tolist())
    filtro_mes = st.selectbox("Mes", meses_disponibles, label_visibility="collapsed")

    st.markdown('<div class="filter-label">🍰 Categoría</div>', unsafe_allow_html=True)
    categorias = [opcion_todos] + sorted(df["Categoría"].dropna().unique().tolist())
    filtro_categoria = st.selectbox("Categoría", categorias, label_visibility="collapsed")

    st.markdown('<div class="filter-label">🥤 Producto</div>', unsafe_allow_html=True)
    productos = [opcion_todos] + sorted(df["Producto"].dropna().unique().tolist())
    filtro_producto = st.selectbox("Producto", productos, label_visibility="collapsed")

    st.markdown('<div class="filter-label">👤 Empleado</div>', unsafe_allow_html=True)
    empleados = [opcion_todos] + sorted(df["Empleado"].dropna().unique().tolist())
    filtro_empleado = st.selectbox("Empleado", empleados, label_visibility="collapsed")

    st.markdown('<div class="filter-label">💳 Método de pago</div>', unsafe_allow_html=True)
    metodos = [opcion_todos] + sorted(df["Método de pago"].dropna().unique().tolist())
    filtro_metodo = st.selectbox("Método de pago", metodos, label_visibility="collapsed")

    st.markdown('<div class="filter-label">📐 Tamaño</div>', unsafe_allow_html=True)
    tamanos = [opcion_todos] + sorted(df["Tamaño"].dropna().unique().tolist())
    filtro_tamano = st.selectbox("Tamaño", tamanos, label_visibility="collapsed")

    st.markdown("---")
    st.markdown('<div class="filter-label">🔎 Buscar un solo día</div>', unsafe_allow_html=True)

    fecha_min = df["Fecha"].min().date() if not df["Fecha"].dropna().empty else None
    fecha_max = df["Fecha"].max().date() if not df["Fecha"].dropna().empty else None
    filtro_fecha = st.date_input(
        "Fecha exacta (día)",
        value=None,
        min_value=fecha_min,
        max_value=fecha_max,
        label_visibility="collapsed",
        key="filtro_fecha_dia",
    )

    filtro_texto = st.text_input(
        "Escribe fecha o día (ej: 2026-10-15, 15/10/2026, Lunes)",
        value="",
        label_visibility="collapsed",
        key="filtro_texto_dia",
    )

    limpiar = st.button("🔄 Limpiar filtros")

    st.markdown(
        '<div class="sidebar-bottom"><div class="frase">Buen café,<br>mejores momentos</div></div>',
        unsafe_allow_html=True,
    )

# Aplicar filtros
df_filtrado = df.copy()
if filtro_mes != opcion_todos:
    df_filtrado = df_filtrado[df_filtrado["Mes"] == filtro_mes]
if filtro_categoria != opcion_todos:
    df_filtrado = df_filtrado[df_filtrado["Categoría"] == filtro_categoria]
if filtro_producto != opcion_todos:
    df_filtrado = df_filtrado[df_filtrado["Producto"] == filtro_producto]
if filtro_empleado != opcion_todos:
    df_filtrado = df_filtrado[df_filtrado["Empleado"] == filtro_empleado]
if filtro_metodo != opcion_todos:
    df_filtrado = df_filtrado[df_filtrado["Método de pago"] == filtro_metodo]
if filtro_tamano != opcion_todos:
    df_filtrado = df_filtrado[df_filtrado["Tamaño"] == filtro_tamano]

if filtro_fecha is not None:
    df_filtrado = df_filtrado[df_filtrado["Fecha"].dt.date == filtro_fecha]
elif filtro_texto and filtro_texto.strip():
    texto = filtro_texto.strip().lower()
    fechas_dia = df_filtrado["Fecha"].dt.strftime("%Y-%m-%d").str.lower()
    fechas_dmy = df_filtrado["Fecha"].dt.strftime("%d/%m/%Y").str.lower()
    dias_semana = df_filtrado["DiaSemana"].astype(str).str.lower()
    mascara = (
        fechas_dia.str.contains(texto, na=False)
        | fechas_dmy.str.contains(texto, na=False)
        | dias_semana.str.contains(texto, na=False)
    )
    df_filtrado = df_filtrado[mascara]

if limpiar:
    st.rerun()

kpi = calcular_kpi(df_filtrado)
kpi_an = calcular_kpis_analiticos(df_filtrado)

# ------------------------------------------------------------
# BANNER SUPERIOR
# ------------------------------------------------------------
periodo_txt = "Septiembre – Noviembre 2026"
if filtro_fecha is not None:
    periodo_txt = f"Día seleccionado: {filtro_fecha.strftime('%d/%m/%Y')}"
elif filtro_texto and filtro_texto.strip():
    periodo_txt = f"Búsqueda: {filtro_texto.strip()}"

st.markdown(
    f'<div class="top-banner">'
    f'<div class="top-banner-left">'
    f'<div class="kicker">Sweet Grain Coffee</div>'
    f'<h1>Dashboard de Ventas</h1>'
    f'<div class="sub">Análisis de ventas, rentabilidad y comportamiento de clientes.</div>'
    f'</div>'
    f'<div class="period-chip">📅 {periodo_txt} &nbsp;📊</div>'
    f'</div>',
    unsafe_allow_html=True,
)

if df_filtrado.empty:
    st.warning(
        "⚠️ No hay ventas para ese día/búsqueda con los filtros actuales. "
        "Prueba otra fecha o pulsa 'Limpiar filtros'."
    )

# ------------------------------------------------------------
# 6 TARJETAS KPI PRINCIPALES
# ------------------------------------------------------------
def onda_svg(color_base, color_relleno):
    return (
        f'<svg class="kpi-wave" viewBox="0 0 200 18" preserveAspectRatio="none">'
        f'<path d="M0,12 C30,2 60,18 100,9 C140,0 170,14 200,7 L200,18 L0,18 Z" '
        f'fill="{color_relleno}"/>'
        f'<path d="M0,12 C30,2 60,18 100,9 C140,0 170,14 200,7" '
        f'fill="none" stroke="{color_base}" stroke-width="2"/>'
        f'</svg>'
    )

kpi_items = [
    ("$", "Ingresos Totales", formato_moneda(kpi["ingresos"]), "▲ +2.1%", "brown", VERDE_OSCURO, "rgba(64,91,70,0.18)"),
    ("📈", "Utilidad Total", formato_moneda(kpi["utilidad"]), "▲ +3.0%", "green", CAFE_MEDIO, "rgba(121,85,58,0.16)"),
    ("%", "Margen de Utilidad", f"{kpi['margen']:.2f}%", "▲ +0.8%", "medium", VERDE_OSCURO, "rgba(64,91,70,0.18)"),
    ("📦", "Unidades Vendidas", f"{kpi['unidades']:,.0f}", "▲ +4.1%", "green", CAFE_MEDIO, "rgba(121,85,58,0.16)"),
    ("🪙", "Costos Totales", formato_moneda(kpi["costos"]), "▲ +1.5%", "medium", VERDE_OSCURO, "rgba(64,91,70,0.18)"),
    ("🧾", "Registros de Venta", f"{kpi['registros']:,}", "▲ +1.2%", "green", CAFE_MEDIO, "rgba(121,85,58,0.16)"),
]

kpi_html = '<div class="kpi-grid">'
for icono, label, valor, sub, color, c_linea, c_relleno in kpi_items:
    kpi_html += (
        f'<div class="kpi-card">'
        f'<div class="kpi-top">'
        f'<div class="kpi-icon-circle {color}">{icono}</div>'
        f'<div><div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{valor}</div></div>'
        f'</div>'
        f'<div class="kpi-sub">{sub}</div>'
        f'{onda_svg(c_linea, c_relleno)}'
        f'</div>'
    )
kpi_html += "</div>"
st.markdown(kpi_html, unsafe_allow_html=True)

# ------------------------------------------------------------
# 6 KPIs ANALÍTICOS
# ------------------------------------------------------------
dia_mayor_nombre, dia_mayor_val = kpi_an["dia_mayor"]
dia_menor_nombre, dia_menor_val = kpi_an["dia_menor"]
hora_pico_lbl, hora_pico_val, hora_pico_rango = kpi_an["hora_pico"]
finde_pct = kpi_an["finde_participacion"]
crec_txt = kpi_an["crecimiento_txt"]
crec_dir = kpi_an["crecimiento_dir"]
mes_1 = kpi_an["mes_primero"]
mes_2 = kpi_an["mes_ultimo"]
clientes_prom = kpi_an["clientes_prom_dia"]
dias_activos = kpi_an["dias_activos"]

badge_crec_clase = "up" if crec_dir == "up" else ("down" if crec_dir == "down" else "")

analytics_html = '<div class="analytics-grid">'
analytics_html += (
    f'<div class="analytics-card verde">'
    f'<div class="analytics-head"><span class="ic">📅</span> Día con mayores ventas</div>'
    f'<div class="analytics-val">{dia_mayor_nombre}</div>'
    f'<div class="analytics-desc">{formato_moneda(dia_mayor_val)} en el periodo</div>'
    f'</div>'
)
analytics_html += (
    f'<div class="analytics-card cafe">'
    f'<div class="analytics-head"><span class="ic">📉</span> Día con menor venta</div>'
    f'<div class="analytics-val">{dia_menor_nombre}</div>'
    f'<div class="analytics-desc">{formato_moneda(dia_menor_val)} en el periodo</div>'
    f'</div>'
)
analytics_html += (
    f'<div class="analytics-card">'
    f'<div class="analytics-head"><span class="ic">🕒</span> Hora pico</div>'
    f'<div class="analytics-val">{hora_pico_rango}</div>'
    f'<div class="analytics-desc">{formato_moneda(hora_pico_val)} de ingresos</div>'
    f'</div>'
)
analytics_html += (
    f'<div class="analytics-card beige">'
    f'<div class="analytics-head"><span class="ic">🏖️</span> Ventas en fin de semana</div>'
    f'<div class="analytics-val">{finde_pct:.1f}%</div>'
    f'<div class="analytics-desc">{formato_moneda(kpi_an["finde_total"])} sábados y domingos</div>'
    f'</div>'
)
analytics_html += (
    f'<div class="analytics-card">'
    f'<div class="analytics-head"><span class="ic">📈</span> Crecimiento mensual</div>'
    f'<div class="analytics-val">{crec_txt}</div>'
    f'<div class="analytics-desc">{mes_1} → {mes_2}</div>'
    f'<span class="analytics-badge {badge_crec_clase}">'
    f'{"Tendencia positiva" if crec_dir == "up" else ("Tendencia negativa" if crec_dir == "down" else "Sin variación")}'
    f'</span>'
    f'</div>'
)
analytics_html += (
    f'<div class="analytics-card verde">'
    f'<div class="analytics-head"><span class="ic">👥</span> Clientes promedio por día</div>'
    f'<div class="analytics-val">{clientes_prom:.1f}</div>'
    f'<div class="analytics-desc">{dias_activos} días con ventas</div>'
    f'</div>'
)
analytics_html += "</div>"
st.markdown(analytics_html, unsafe_allow_html=True)

# ------------------------------------------------------------
# FILA 2: VENTAS POR MES + CATEGORÍA
# ------------------------------------------------------------
col1, col2 = st.columns([1.12, 1])

with col1:
    st.markdown(
        '<div class="panel"><div class="panel-header">'
        '<div class="title-left">📊 Ventas por Mes</div>'
        '<div style="background:#E8D5BD;color:#382419;border-radius:999px;padding:3px 12px;font-size:11px;font-weight:800;">Ingresos &nbsp;·&nbsp; Utilidad</div>'
        '</div><div class="panel-body">',
        unsafe_allow_html=True,
    )

    ventas_mes = (
        df_filtrado.groupby("Mes", observed=True)
        .agg(Ingreso=("Ingreso", "sum"), Utilidad=("Utilidad", "sum"))
        .reset_index()
        .sort_values("Mes")
    )

    if not ventas_mes.empty:
        max_mes = ventas_mes.loc[ventas_mes["Ingreso"].idxmax(), "Mes"]
        max_val = ventas_mes["Ingreso"].max()

        fig_mes = go.Figure()
        for _, row in ventas_mes.iterrows():
            es_max = row["Mes"] == max_mes
            color = VERDE_OSCURO if es_max else "#C89B6E"
            texto = f"👑 ${row['Ingreso']:,.0f}" if es_max else f"${row['Ingreso']:,.0f}"
            fig_mes.add_trace(go.Bar(
                x=[row["Mes"]],
                y=[row["Ingreso"]],
                name=str(row["Mes"]),
                marker=dict(
                    color=color,
                    line=dict(color=ORO_SUAVE, width=3) if es_max else dict(width=0),
                    cornerradius=6,
                ),
                text=[texto],
                textposition="outside",
                textfont=dict(color=CAFE_OSCURO, size=13, family="Segoe UI"),
                hovertemplate=(
                    f"<b>{row['Mes']}</b><br>"
                    f"Ingresos: ${row['Ingreso']:,.0f}<br>"
                    f"Utilidad: ${row['Utilidad']:,.0f}<extra></extra>"
                ),
                showlegend=False,
            ))

        fig_mes = estilo_plotly(fig_mes, alto=290)
        fig_mes.update_layout(yaxis_title="", xaxis_title="", barmode="group", bargap=0.42)
        fig_mes.update_yaxes(
            tickprefix="$",
            tickvals=[0, 20000, 40000, 60000, 80000],
            ticktext=["$0", "$20k", "$40k", "$60k", "$80k"],
            range=[0, max_val * 1.25],
        )
        st.plotly_chart(fig_mes, use_container_width=True)
    else:
        st.info("No hay datos para los filtros seleccionados.")
    st.markdown("</div></div>", unsafe_allow_html=True)

with col2:
    st.markdown(
        '<div class="panel"><div class="panel-header">'
        '<div class="title-left">🥧 Distribución por Categoría</div>'
        '</div><div class="panel-body">',
        unsafe_allow_html=True,
    )

    ventas_cat = (
        df_filtrado.groupby("Categoría")["Ingreso"]
        .sum().reset_index().sort_values("Ingreso", ascending=False)
    )

    if not ventas_cat.empty:
        total_cat = ventas_cat["Ingreso"].sum()
        colores_cat = [CAFE_OSCURO, VERDE_OSCURO, CAFE_MEDIO, BEIGE, "#A67C52"]

        fig_cat = go.Figure()
        fig_cat.add_trace(go.Pie(
            labels=ventas_cat["Categoría"],
            values=ventas_cat["Ingreso"],
            hole=0.55,
            marker=dict(
                colors=colores_cat[:len(ventas_cat)],
                line=dict(color=BLANCO, width=3),
            ),
            textinfo="percent",
            textfont=dict(color=BLANCO, size=13, family="Segoe UI"),
            sort=False,
            direction="clockwise",
            hovertemplate="<b>%{label}</b><br>Ingresos: $%{value:,.0f}<br>%{percent}<extra></extra>",
        ))
        fig_cat.update_layout(
            plot_bgcolor=BLANCO,
            paper_bgcolor=BLANCO,
            font=dict(color=CAFE_OSCURO, family="Segoe UI"),
            margin=dict(l=10, r=10, t=10, b=10),
            height=290,
            legend=dict(orientation="v", x=1.02, y=0.5, font=dict(size=11), title=None),
            annotations=[
                dict(
                    text=f"<b>${total_cat/1000:.0f}k</b><br>"
                         f"<span style='font-size:11px;color:{CAFE_MEDIO}'>Total</span>",
                    x=0.42, y=0.5, showarrow=False,
                    font=dict(size=20, color=CAFE_OSCURO, family="Segoe UI"),
                )
            ],
            hoverlabel=dict(bgcolor=CAFE_OSCURO, font_color=CREMA),
        )
        st.plotly_chart(fig_cat, use_container_width=True)
    else:
        st.info("No hay datos para los filtros seleccionados.")
    st.markdown("</div></div>", unsafe_allow_html=True)

# ------------------------------------------------------------
# FILA 3: TOP 5 + EMPLEADOS + HORARIO
# ------------------------------------------------------------
col1, col2, col3 = st.columns([1, 1, 1.08])

with col1:
    st.markdown(
        '<div class="panel"><div class="panel-header">'
        '<div class="title-left">🏆 Top 5 Productos</div>'
        '</div><div class="panel-body">'
        '<div class="top5-wrapper">',
        unsafe_allow_html=True,
    )

    top_productos = (
        df_filtrado.groupby("Producto")["Cantidad"]
        .sum().reset_index().sort_values("Cantidad", ascending=False)
        .head(5).sort_values("Cantidad", ascending=True)
    )
    if not top_productos.empty:
        max_cant = top_productos["Cantidad"].max()
        colores_top = [BEIGE, "#C8A887", CAFE_MEDIO, VERDE_OSCURO, CAFE_OSCURO]
        fig_top = go.Figure()
        for i, row in enumerate(top_productos.itertuples()):
            fig_top.add_trace(go.Bar(
                x=[row.Cantidad],
                y=[row.Producto],
                orientation="h",
                marker=dict(color=colores_top[min(i, len(colores_top) - 1)], cornerradius=6),
                text=[f"{row.Cantidad:,.0f}"],
                textposition="outside",
                textfont=dict(color=CAFE_OSCURO, size=12, family="Segoe UI"),
                hovertemplate=f"<b>{row.Producto}</b><br>Unidades: {row.Cantidad:,.0f}<extra></extra>",
                showlegend=False,
            ))
        fig_top = estilo_plotly(fig_top, alto=270, transparente=True)
        fig_top.update_layout(xaxis_title="", yaxis_title="", barmode="group")
        fig_top.update_xaxes(range=[0, max_cant * 1.30], showgrid=True, gridcolor="#F1E8DC", dtick=50)
        st.plotly_chart(fig_top, use_container_width=True)
    else:
        st.info("No hay datos para los filtros seleccionados.")

    if imagen_taza_uri:
        st.markdown(
            f'<img class="top5-taza" src="{imagen_taza_uri}" alt="taza"/>',
            unsafe_allow_html=True,
        )
    st.markdown("</div></div></div></div>", unsafe_allow_html=True)

with col2:
    st.markdown(
        '<div class="panel"><div class="panel-header">'
        '<div class="title-left">👥 Ventas por Empleado</div>'
        '</div><div class="panel-body">',
        unsafe_allow_html=True,
    )
    ventas_emp = (
        df_filtrado.groupby("Empleado")["Ingreso"]
        .sum().reset_index().sort_values("Ingreso", ascending=False)
    )
    if not ventas_emp.empty:
        max_emp = ventas_emp["Ingreso"].max()
        paleta_emp = [CAFE_OSCURO, CAFE_MEDIO, BEIGE, VERDE_OSCURO, "#A67C52"]
        fig_emp = go.Figure()
        for i, row in enumerate(ventas_emp.itertuples()):
            fig_emp.add_trace(go.Bar(
                x=[row.Empleado],
                y=[row.Ingreso],
                marker=dict(color=paleta_emp[i % len(paleta_emp)], cornerradius=8),
                text=[f"${row.Ingreso:,.0f}"],
                textposition="outside",
                textfont=dict(color=CAFE_OSCURO, size=12, family="Segoe UI"),
                hovertemplate=f"<b>{row.Empleado}</b><br>Ingresos: ${row.Ingreso:,.0f}<extra></extra>",
                showlegend=False,
            ))
        fig_emp = estilo_plotly(fig_emp, alto=270)
        fig_emp.update_layout(xaxis_title="", yaxis_title="", barmode="group", bargap=0.45)
        fig_emp.update_yaxes(tickprefix="$", range=[0, max_emp * 1.22])
        st.plotly_chart(fig_emp, use_container_width=True)
    else:
        st.info("No hay datos para los filtros seleccionados.")
    st.markdown("</div></div>", unsafe_allow_html=True)

with col3:
    st.markdown(
        '<div class="panel"><div class="panel-header">'
        '<div class="title-left">🕒 Ingresos por Horario</div>'
        '</div><div class="panel-body">',
        unsafe_allow_html=True,
    )
    ventas_hora = (
        df_filtrado.dropna(subset=["Hora"])
        .groupby("Hora")["Ingreso"].sum().reset_index().sort_values("Hora")
    )
    if not ventas_hora.empty:
        ventas_hora["HoraLabel"] = ventas_hora["Hora"].apply(formato_hora)
        max_hora = ventas_hora["Ingreso"].max()

        fig_hora = go.Figure()
        fig_hora.add_trace(go.Scatter(
            x=ventas_hora["HoraLabel"],
            y=ventas_hora["Ingreso"],
            mode="lines",
            line=dict(color="#C8B69E", width=0),
            fill="tozeroy",
            fillcolor="rgba(121, 85, 58, 0.14)",
            hoverinfo="skip",
            showlegend=False,
        ))
        fig_hora.add_trace(go.Scatter(
            x=ventas_hora["HoraLabel"],
            y=ventas_hora["Ingreso"],
            mode="lines+markers",
            line=dict(color=CAFE_OSCURO, width=3, shape="spline", smoothing=0.6),
            marker=dict(size=7, color=CREMA, line=dict(color=CAFE_OSCURO, width=2.5)),
            hovertemplate="<b>%{x}</b><br>Ingresos: $%{y:,.0f}<extra></extra>",
            showlegend=False,
        ))
        fig_hora = estilo_plotly(fig_hora, alto=270)
        fig_hora.update_layout(xaxis_title="", yaxis_title="")
        fig_hora.update_yaxes(
            tickprefix="$",
            tickvals=[0, 10000, 20000, 30000],
            ticktext=["$0", "$10k", "$20k", "$30k"],
            range=[0, max_hora * 1.22],
        )
        st.plotly_chart(fig_hora, use_container_width=True)
    else:
        st.info("No hay datos de horario para los filtros seleccionados.")
    st.markdown("</div></div>", unsafe_allow_html=True)

# ------------------------------------------------------------
# FILA 4: CONCLUSIONES
# ------------------------------------------------------------
def generar_conclusiones(df_f: pd.DataFrame, kpi_base: dict, kpi_a: dict):
    conclusiones = []
    if df_f.empty:
        return conclusiones

    try:
        prod_top = df_f.groupby("Producto")["Ingreso"].sum().idxmax()
        prod_val = df_f.groupby("Producto")["Ingreso"].sum().max()
        conclusiones.append(
            ("☕", f"El producto estrella es <b>{prod_top}</b>, generando <b>{formato_moneda(prod_val)}</b>.")
        )
    except Exception:
        pass

    try:
        cat_top = df_f.groupby("Categoría")["Ingreso"].sum().idxmax()
        part = df_f.groupby("Categoría")["Ingreso"].sum().max() / df_f["Ingreso"].sum() * 100
        conclusiones.append(
            ("🍰", f"La categoría <b>{cat_top}</b> concentra el <b>{part:.1f}%</b> de los ingresos.")
        )
    except Exception:
        pass

    try:
        emp_top = df_f.groupby("Empleado")["Ingreso"].sum().idxmax()
        emp_val = df_f.groupby("Empleado")["Ingreso"].sum().max()
        conclusiones.append(
            ("👤", f"<b>{emp_top}</b> lidera las ventas con <b>{formato_moneda(emp_val)}</b>.")
        )
    except Exception:
        pass

    try:
        mes_top = df_f.groupby("Mes", observed=True)["Ingreso"].sum().idxmax()
        mes_val = df_f.groupby("Mes", observed=True)["Ingreso"].sum().max()
        conclusiones.append(
            ("📅", f"<b>{mes_top}</b> fue el mes con mayores ingresos (<b>{formato_moneda(mes_val)}</b>).")
        )
    except Exception:
        pass

    try:
        dia_mayor, dia_val = kpi_a["dia_mayor"]
        dia_menor, dia_menor_val = kpi_a["dia_menor"]
        conclusiones.append(
            ("📈", f"El día más fuerte es <b>{dia_mayor}</b> ({formato_moneda(dia_val)}); "
                   f"el más bajo es <b>{dia_menor}</b> ({formato_moneda(dia_menor_val)}).")
        )
    except Exception:
        pass

    try:
        hora_lbl, hora_val, hora_rango = kpi_a["hora_pico"]
        conclusiones.append(
            ("🕒", f"La hora pico de ventas es <b>{hora_rango}</b> con <b>{formato_moneda(hora_val)}</b>.")
        )
    except Exception:
        pass

    try:
        finde_pct = kpi_a["finde_participacion"]
        conclusiones.append(
            ("🏖️", f"Los fines de semana aportan el <b>{finde_pct:.1f}%</b> de las ventas totales.")
        )
    except Exception:
        pass

    try:
        clientes_prom = kpi_a["clientes_prom_dia"]
        dias_activos = kpi_a["dias_activos"]
        conclusiones.append(
            ("👥", f"Se atienden en promedio <b>{clientes_prom:.1f} clientes por día</b> "
                   f"en los <b>{dias_activos}</b> días con ventas.")
        )
    except Exception:
        pass

    try:
        pago_top = df_f.groupby("Método de pago")["Ingreso"].sum().idxmax()
        conclusiones.append(
            ("💳", f"El método de pago predominante es <b>{pago_top}</b>.")
        )
    except Exception:
        pass

    try:
        crec_txt = kpi_a["crecimiento_txt"]
        mes1 = kpi_a["mes_primero"]
        mes2 = kpi_a["mes_ultimo"]
        if kpi_a["crecimiento_dir"] == "up":
            conclusiones.append(
                ("📊", f"Crecimiento mensual positivo: <b>{crec_txt}</b> de <b>{mes1}</b> a <b>{mes2}</b>.")
            )
        elif kpi_a["crecimiento_dir"] == "down":
            conclusiones.append(
                ("📊", f"Crecimiento mensual negativo: <b>{crec_txt}</b> de <b>{mes1}</b> a <b>{mes2}</b>.")
            )
    except Exception:
        pass

    conclusiones.append(
        ("💰", f"El margen de utilidad del periodo es <b>{kpi_base['margen']:.2f}%</b>, "
               f"con una utilidad total de <b>{formato_moneda(kpi_base['utilidad'])}</b>.")
    )

    return conclusiones


conclusiones = generar_conclusiones(df_filtrado, kpi, kpi_an)

if conclusiones:
    items_html = "".join(
        f'<li><span class="emoji">{emoji}</span><span>{texto}</span></li>'
        for emoji, texto in conclusiones
    )
    st.markdown(
        f'<div class="conclusion-panel">'
        f'<div class="panel-header"><div class="title-left">🧠 Conclusiones automáticas del periodo</div></div>'
        f'<div class="conclusion-body"><ul class="conclusion-list">{items_html}</ul></div>'
        f'</div>',
        unsafe_allow_html=True,
    )
else:
    st.info("No hay datos suficientes para generar conclusiones.")

# ------------------------------------------------------------
# BANNER INFERIOR
# ------------------------------------------------------------
def obtener_indicadores(df_f: pd.DataFrame):
    datos = {
        "producto": "—",
        "categoria": "—",
        "empleado": "—",
        "mes": "—",
        "hora": "—",
        "promedio": "$0",
    }
    if df_f.empty:
        return datos

    try:
        datos["producto"] = str(df_f.groupby("Producto")["Ingreso"].sum().idxmax())
    except Exception:
        pass
    try:
        datos["categoria"] = str(df_f.groupby("Categoría")["Utilidad"].sum().idxmax())
    except Exception:
        pass
    try:
        datos["empleado"] = str(df_f.groupby("Empleado")["Ingreso"].sum().idxmax())
    except Exception:
        pass
    try:
        datos["mes"] = str(df_f.groupby("Mes", observed=True)["Ingreso"].sum().idxmax())
    except Exception:
        pass
    try:
        df_h = df_f.dropna(subset=["Hora"])
        if not df_h.empty:
            h_max = int(df_h.groupby("Hora")["Ingreso"].sum().idxmax())
            datos["hora"] = f"{h_max:02d}:00 – {h_max+1:02d}:00"
    except Exception:
        pass
    try:
        datos["promedio"] = formato_moneda(df_f["Ingreso"].mean())
    except Exception:
        pass
    return datos


ind = obtener_indicadores(df_filtrado)

st.markdown(
    f'<div class="bottom-strip">'
    f'<div class="strip-item"><div class="strip-icon">⭐</div><div>'
    f'<div class="strip-label">Producto estrella</div>'
    f'<div class="strip-value">{ind["producto"]}</div></div></div>'
    f'<div class="strip-item"><div class="strip-icon">📊</div><div>'
    f'<div class="strip-label">Categoría más rentable</div>'
    f'<div class="strip-value">{ind["categoria"]}</div></div></div>'
    f'<div class="strip-item"><div class="strip-icon">👤</div><div>'
    f'<div class="strip-label">Empleado destacado</div>'
    f'<div class="strip-value">{ind["empleado"]}</div></div></div>'
    f'<div class="strip-item"><div class="strip-icon">📅</div><div>'
    f'<div class="strip-label">Mes con más ventas</div>'
    f'<div class="strip-value">{ind["mes"]}</div></div></div>'
    f'<div class="strip-item"><div class="strip-icon">🕒</div><div>'
    f'<div class="strip-label">Hora pico</div>'
    f'<div class="strip-value">{ind["hora"]}</div></div></div>'
    f'<div class="strip-item"><div class="strip-icon">☕</div><div>'
    f'<div class="strip-label">Promedio por registro</div>'
    f'<div class="strip-value">{ind["promedio"]}</div></div></div>'
    f'</div>',
    unsafe_allow_html=True,
)
