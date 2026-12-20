
import base64
from pathlib import Path

import matplotlib.pyplot as plt
import streamlit as st
from main import Kredyt


st.set_page_config(
    page_title="Kalkulator kredytowy",
    page_icon="Logo.png",
    layout="wide"
)


if "moj_kredyt" not in st.session_state:
    st.session_state.moj_kredyt = None


def wyswietl_animacje():
    sciezka_video = Path(__file__).parent / "animacja.mp4"

    with open(sciezka_video, "rb") as plik:
        video = base64.b64encode(plik.read()).decode()

    st.markdown(
        f"""
        <div style="
            position: fixed;
            top: 0;
            left: 270px;
            width: calc(100vw - 270px);
            height: 100vh;
            overflow: hidden;
            background: #172D50;
            z-index: 1;
        ">
            <video autoplay loop muted playsinline style="
                width: 100%;
                height: 100%;
                object-fit: cover;
                display: block;
            ">
                <source src="data:video/mp4;base64,{video}" type="video/mp4">
            </video>
        </div>
        """,
        unsafe_allow_html=True
    )


st.markdown("""
<style>

.stApp {
    background: #C29659;
}

header[data-testid="stHeader"],
[data-testid="stHeader"] {
    display: none !important;
    visibility: hidden !important;
    height: 0 !important;
    min-height: 0 !important;
}

[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stAppDeployButton"],
#MainMenu,
footer {
    display: none !important;
    visibility: hidden !important;
}

[data-testid="stAppViewContainer"] > .main {
    padding-top: 0 !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E0E0E0;
}

h1, h2, h3, h4, p, label,
[data-testid="stCaptionContainer"],
[data-testid="stMarkdownContainer"] {
    color: #111111 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #111111 !important;
}

[data-testid="stMetric"] {
    background-color: #F7F3ED;
    border: 1px solid #A77D46;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 3px 12px rgba(0, 0, 0, 0.08);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {
    color: #111111 !important;
}

[data-testid="stSidebar"] .stButton > button {
    background-color: #111111 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px;
    padding: 0.65rem 1rem;
    font-weight: 600;
    box-shadow: none !important;
}

[data-testid="stSidebar"] .stButton > button p {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] .stButton > button:hover {
    background-color: #333333 !important;
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] .stNumberInputContainer {
    background-color: #C29659 !important;
    border: 1px solid #A77D46 !important;
    border-radius: 9px !important;
    box-shadow: none !important;
    overflow: hidden !important;
}

[data-testid="stSidebar"] input[data-testid="stNumberInputField"] {
    background-color: #C29659 !important;
    color: #111111 !important;
    -webkit-text-fill-color: #111111 !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
}

[data-testid="stSidebar"] input[data-testid="stNumberInputField"]:focus,
[data-testid="stSidebar"] input[data-testid="stNumberInputField"]:focus-visible {
    background-color: #C29659 !important;
    color: #111111 !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
}

[data-testid="stSidebar"] .stNumberInputContainer button,
[data-testid="stSidebar"] .stNumberInputContainer button:hover,
[data-testid="stSidebar"] .stNumberInputContainer button:focus,
[data-testid="stSidebar"] .stNumberInputContainer button:focus-visible,
[data-testid="stSidebar"] .stNumberInputContainer button:active {
    background: #C29659 !important;
    background-color: #C29659 !important;
    color: #111111 !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
}

[data-testid="stSidebar"] .stNumberInputContainer button svg {
    color: #111111 !important;
    fill: #111111 !important;
}

[data-testid="stSidebar"] .stNumberInputContainer button span,
[data-testid="stSidebar"] .stNumberInputContainer button div {
    color: #111111 !important;
    background: transparent !important;
}

.stButton > button {
    background-color: #111111 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button p {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background-color: #333333 !important;
    color: #FFFFFF !important;
}

.stDownloadButton > button {
    background-color: #111111 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px;
    font-weight: 600;
}

.stDownloadButton > button p {
    color: #FFFFFF !important;
}

[data-testid="stDataFrame"] {
    background-color: #F7F3ED;
    border: 1px solid #A77D46;
    border-radius: 10px;
    overflow: hidden;
}

[data-testid="stSelectbox"] {
    background-color: transparent !important;
}

[data-testid="stSelectbox"] label {
    background-color: transparent !important;
    color: #111111 !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #111111 !important;
    border: 1px solid #111111 !important;
    border-radius: 9px !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] * {
    color: #FFFFFF !important;
}

[data-testid="stSelectbox"] svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}

[data-baseweb="popover"] [role="option"] {
    background-color: #111111 !important;
    color: #FFFFFF !important;
}

[data-baseweb="popover"] [role="option"]:hover {
    background-color: #333333 !important;
    color: #FFFFFF !important;
}

hr {
    border-color: #A77D46;
}

</style>
""", unsafe_allow_html=True)


st.sidebar.title("Parametry kredytu")
st.sidebar.caption("Wprowadź dane do obliczeń")


kwota = st.sidebar.number_input(
    "Kwota kredytu (zł)",
    min_value=1000,
    max_value=1000000,
    value=30000,
    step=1000
)

lata = st.sidebar.number_input(
    "Okres kredytowania (lata)",
    min_value=1,
    max_value=35,
    value=3
)

oprocentowanie = st.sidebar.number_input(
    "Oprocentowanie roczne (%)",
    min_value=0.0,
    max_value=30.0,
    value=12.0,
    step=0.5
)

st.sidebar.divider()


oblicz = st.sidebar.button(
    "Oblicz kredyt",
    use_container_width=True
)


if oblicz:
    st.session_state.moj_kredyt = Kredyt(
        kwota,
        lata,
        oprocentowanie
    )


if st.session_state.moj_kredyt is not None:

    moj_kredyt = st.session_state.moj_kredyt

    kol1, kol2 = st.columns([5, 1])

    with kol1:
        st.title("Kalkulator kredytowy")

    with kol2:
        if st.button("← Strona główna", use_container_width=True):
            st.session_state.moj_kredyt = None
            st.rerun()

    st.caption("ANALIZA FINANSOWA / KALKULATOR RAT")

    st.write(
        "Oblicz raty, porównaj koszty i sprawdź harmonogram spłaty."
    )

    st.divider()

    st.header("Podsumowanie kredytu")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Kwota kredytu",
            f"{moj_kredyt.kwota_kredytu:,.2f} zł"
        )

    with col2:
        st.metric(
            "Liczba rat",
            moj_kredyt.liczba_rat
        )

    with col3:
        st.metric(
            "Rata stała",
            f"{moj_kredyt.rata_stala():,.2f} zł"
        )

    with col4:
        st.metric(
            "Pierwsza rata malejąca",
            f"{moj_kredyt.harmonogram_malejacy()[0][3]:,.2f} zł"
        )

    st.divider()

    st.header("Porównanie kosztów")

    koszt_staly = moj_kredyt.calkowity_koszt_staly()
    koszt_malejacy = moj_kredyt.calkowity_koszt()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Koszt rat stałych",
            f"{koszt_staly:,.2f} zł"
        )

    with col2:
        st.metric(
            "Koszt rat malejących",
            f"{koszt_malejacy:,.2f} zł"
        )

    with col3:
        st.metric(
            "Różnica kosztów",
            f"{abs(koszt_staly - koszt_malejacy):,.2f} zł"
        )

    st.divider()

    st.header("Porównanie wysokości rat")

    harmonogram_staly = moj_kredyt.harmonogram_staly()
    harmonogram_malejacy = moj_kredyt.harmonogram_malejacy()

    numery_rat = [wiersz[0] for wiersz in harmonogram_staly]
    raty_stale = [wiersz[3] for wiersz in harmonogram_staly]
    raty_malejace = [wiersz[3] for wiersz in harmonogram_malejacy]

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.plot(
        numery_rat,
        raty_stale,
        label="Raty stałe",
        linewidth=2.5,
        color="#111111"
    )

    ax.plot(
        numery_rat,
        raty_malejace,
        label="Raty malejące",
        linewidth=2.5,
        color="#8A6335"
    )

    ax.set_xlabel("Numer raty", color="#111111")
    ax.set_ylabel("Kwota raty (zł)", color="#111111")
    ax.tick_params(axis="both", colors="#111111")

    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, 1.12),
        ncol=2,
        frameon=False,
        labelcolor="#111111"
    )

    fig.subplots_adjust(top=0.82)

    ax.grid(alpha=0.2)

    fig.patch.set_facecolor("#F7F3ED")
    ax.set_facecolor("#F7F3ED")

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    st.header("Struktura rat")

    typ_wykresu = st.selectbox(
        "Wybierz rodzaj rat",
        ["Raty stałe", "Raty malejące"],
        key="typ_wykresu"
    )

    if typ_wykresu == "Raty stałe":
        harmonogram = harmonogram_staly
    else:
        harmonogram = harmonogram_malejacy

    numery = [wiersz[0] for wiersz in harmonogram]
    kapital = [wiersz[1] for wiersz in harmonogram]
    odsetki = [wiersz[2] for wiersz in harmonogram]

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.bar(
        numery,
        kapital,
        label="Kapitał",
        color="#111111"
    )

    ax.bar(
        numery,
        odsetki,
        bottom=kapital,
        label="Odsetki",
        color="#8A6335"
    )

    ax.set_xlabel("Numer raty", color="#111111")
    ax.set_ylabel("Kwota (zł)", color="#111111")
    ax.tick_params(axis="both", colors="#111111")

    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, 1.12),
        ncol=2,
        frameon=False,
        labelcolor="#111111"
    )

    fig.subplots_adjust(top=0.82)

    ax.grid(axis="y", alpha=0.2)

    fig.patch.set_facecolor("#F7F3ED")
    ax.set_facecolor("#F7F3ED")

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    st.header("Harmonogram spłat")

    typ_rat = st.selectbox(
        "Wybierz rodzaj rat",
        ["Raty stałe", "Raty malejące"],
        key="typ_tabeli"
    )

    if typ_rat == "Raty stałe":
        tabela = moj_kredyt.df_harmonogram_staly()
    else:
        tabela = moj_kredyt.df_harmonogram_malejacy()

    st.dataframe(
        tabela,
        use_container_width=True
    )

    csv = tabela.to_csv(
        sep=";",
        encoding="utf-8-sig"
    )

    st.download_button(
        label="Pobierz harmonogram CSV",
        data=csv,
        file_name=f"harmonogram_{typ_rat.lower().replace(' ', '_')}.csv",
        mime="text/csv"
    )

else:
    wyswietl_animacje()
