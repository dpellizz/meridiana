
# ============================================================
# MERIDIANA FREECAD - PARAMETRI GENERALI
# ============================================================

import datetime
import math
from pprint import pprint

from profili import PROFILI, PROFILO_ATTIVO


PARAMETRI = {

    # --------------------------------------------------------
    # POSIZIONE GEOGRAFICA
    # --------------------------------------------------------
    # Latitudine geografica in gradi decimali (-90, 90).
    # Nord positivo, Sud negativo.
    #
    # Longitudine geografica in gradi decimali (-180, 180).
    # Est positivo, Ovest negativo.
    #
    "latitudine": 0,
    "longitudine": 0,
    
    # --------------------------------------------------------
    # INCLINAZIONI DEL QUADRANTE
    # --------------------------------------------------------

    # Inclinazione rispetto al piano orizzontale: da -90 (verticale)
    # a 0 (orizzontale).
    "inclinazione_nord": 0.0,

    # Rotazione della normale verso Est/Ovest, da -180 a 180 gradi.
    "inclinazione_est": 0.0,

    # --------------------------------------------------------
    # DIMENSIONI QUADRANTE (mm)
    # --------------------------------------------------------

    # Larghezza del quadrante lungo l'asse X, in mm.
    "larghezza": 0.0,

    # Altezza del quadrante lungo l'asse Y, in mm.
    "altezza": 0.0,

    # Spessore della piastra, in mm.
    "spessore_piastra": 2.0,

    # --------------------------------------------------------
    # POSIZIONE PROIEZIONE PUNTA GNOMONE
    # --------------------------------------------------------

    # Quota verticale della proiezione della punta.
    # E' una frazione dell'altezza: 0 = bordo inferiore,
    # 1 = bordo superiore.
    "posizione_y_punta_gnomone": 0.0,

    # Posizione orizzontale della proiezione della punta come frazione
    # della larghezza: 0 = bordo sinistro, 1 = destro.
    "posizione_x_punta_gnomone": 0.0,

    # --------------------------------------------------------
    # GNOMONE (mm)
    # --------------------------------------------------------

    # Altezza della punta dello stilo o del nodus dal quadrante, in mm.
    "altezza_punta_nodus_quadrante": 60.0,

    # Raggio del cilindro dello gnomone, in mm.
    "raggio_gnomone": 1.0,

    # Raggio dei punti di riferimento dello gnomone, in mm.
    "raggio_punti_riferimento_gnomone": 0.5,

    # Soglia angolare per la scelta del gnomone.
    # Angolo effettivo <= soglia: nodus rettangolare.
    # Angolo effettivo > soglia: stilo classico.
    "angolo_limite_nodus_rettangolare": 1.0,

    # --------------------------------------------------------
    # CURVE CALENDARIALI
    # --------------------------------------------------------

    # Anno usato per declinazione solare, analemmi e date.
    "anno": 2026,

    # Elenco delle curve calendariali da disegnare.
    # Ogni elemento e':
    # (etichetta, mese, giorno, declinazione_gradi).
    #
    # Se declinazione_gradi e' None, viene calcolata dalla
    # data. Se e' un numero, viene usata quella declinazione
    # in gradi; 0.0 rappresenta la curva teorica degli
    # equinozi.
    #
    # Le date non devono essere duplicate.
    "definizioni_curve_calendariali": [

        ("EQUI PRIMAVERA", 3, 20, 0.0),
        
        ("SOLSTIZIO ESTIVO", 6, 21, None),

        ("EQUI AUTUNNO", 9, 23, 0.0),

        ("SOLSTIZIO INVERNALE", 12, 21, None),

    ],

    # Numero di campioni per ogni curva calendariale.
    # Valori maggiori producono curve piu' regolari ma
    # richiedono piu' tempo per la generazione.
    "campioni_curve": 2000,

    # Se True, estende le curve secondo la geometria solare
    # anche oltre i periodi di illuminazione effettiva.
    # I tratti fuori dalla piastra vengono comunque esclusi.
    "disegna_curve_oltre_illuminazione": True,

    # Elenco degli istanti da rappresentare con un punto.
    # Ogni elemento e':
    # (mese, giorno, ora, minuto).
    "istanti_da_rappresentare": [
        (3,7, 12, 00),
        (11,18,12,00),
        (8, 2, 12, 00),
        (7, 17, 12, 00),
        (12,31,12,00),
        (11,12,12,00)
    ],

    # Diametro dei punti sul quadrante, in mm.
    "diametro_punti_data": 0.2,

    # --------------------------------------------------------
    # ANALEMMA
    # --------------------------------------------------------

    # Se True, disegna l'analemma.
    "crea_analemma": True,

    # Se True, crea un analemma separato per ogni ora
    # in cui la superficie e' illuminata almeno un giorno
    # dell'anno. Se False, usa solo ora_analemma.
    "analemma_per_ogni_ora_illuminata": True,

    # Se True, disegna l'intero analemma geometrico, anche nei
    # tratti in cui il Sole non illumina la superficie.
    # I tratti fuori dalla piastra vengono comunque esclusi.
    "disegna_analemma_oltre_illuminazione": False,

    # Ora dell'analemma singolo, in ore decimali.
    # None seleziona automaticamente:
    # SUD = 12
    # EST = 9
    # OVEST = 15
    # ORIZZONTALE = 12
    "ora_analemma": 12,

    # Intervallo tra gli analemmi quando sono attive tutte
    # le ore illuminate. Valori consigliati: 60, 30 oppure
    # 5 minuti.
    "passo_analemma_minuti": 60,

    # Periodo dell'analemma:
    # anno_intero, solstizio_invernale_estivo oppure
    # solstizio_estivo_invernale. Gli estremi sono inclusi.
    "periodo_analemma": "anno_intero",

    # Riferimento temporale di linee orarie e analemma:
    # solare_medio_locale, CET oppure CEST.
    "riferimento_orario": "CET",

    # Meridiano centrale del fuso, in gradi di longitudine.
    # Usato solo con CET o CEST; per l'Italia e' 15 gradi Est.
    "meridiano_centrale_fuso": 15.0,

    # --------------------------------------------------------
    # CREAZIONE OGGETTI
    # --------------------------------------------------------

    # Se True, crea le linee orarie.
    "crea_linee_orarie": True,

    # Se True, crea la piastra del quadrante.
    "crea_piastra": True,

    # Se True, crea lo gnomone 3D.
    "crea_gnomone": True,

    # Se True, evidenzia in 2D i punti di attacco e la proiezione
    # della punta dello gnomone.
    "crea_riferimento_gnomone": True,

    # Se True, esporta il quadrante in un PDF a scala 1:1.
    "esporta_pdf_scala_1_1": True,

    # Percorso del PDF esportato, relativo o assoluto.
    "percorso_pdf": "/Users/dpellizz/Downloads/meridiana_1_1.pdf",

    # Margine su ciascun lato della pagina PDF, in mm.
    "margine_pdf": 15.0,

    # Se True, crea titolo e informazioni descrittive.
    "crea_etichette_descrittive": True,

    # Se True, crea le etichette delle ore.
    "crea_etichette_ore": True,

    # Se True, crea le etichette di equinozi, solstizi e date
    # calendariali.
    "crea_etichette_curve": True,

    # --------------------------------------------------------
    # VISUALIZZAZIONE
    # --------------------------------------------------------

    # Quota Z comune di linee, curve e testi stampabili, in mm.
    "quota_z_geometrie": 0.0,

    # Spessore grafico delle linee in FreeCAD.
    "spessore_linee": 5.0,

    # Spessore della linea di collegamento dei riferimenti dello
    # gnomone in FreeCAD.
    "spessore_riferimento_gnomone": 1.0,

    # Spessore delle sole linee orarie. La linea di mezzogiorno
    # e' disegnata 0.8 piu' spessa.
    "spessore_linee_orarie": 0.5,

    # Se True, le linee orarie sono tratteggiate.
    "linee_orarie_tratteggiate": True,

    # Se True, ogni linea oraria e' limitata al tratto compreso tra
    # le ombre dei due solstizi. Per EST e OVEST questo e' gia'
    # il comportamento standard.
    "limita_linee_orarie_ai_solstizi": True,

    # Lunghezza del tratto e dello spazio del tratteggio, in mm.
    "tratto_linee_orarie": 10.0,
    "spazio_linee_orarie": 5.0,

    # Spessore grafico degli analemmi in FreeCAD.
    "spessore_analemma": 2.0,

    # Distanza aggiuntiva delle etichette dalle geometrie, in mm.
    "margine_etichette": 1.0,

    # Dimensione delle etichette di ore e curve, in mm.
    "dimensione_testo": 5.0,

    # Dimensione del titolo e delle informazioni del quadrante, in mm.
    "dimensione_titolo": 5.0,

    # Se True, stampa nel report le ore illuminate e le
    # principali scelte geometriche e temporali.
    "modalita_diagnostica": False,

    # Colore RGB della piastra, componenti tra 0 e 1.
    "colore_piastra": (1.00, 1.00, 1.00),

    # Colore RGB delle linee orarie.
    #"colore_linee_orarie": (0.12, 0.20, 0.38),
    "colore_linee_orarie": (0.0, 0.0, 0.0),

    # Colore RGB della linea di mezzogiorno.
    "colore_mezzogiorno": (0.80, 0.12, 0.08),

    # Colore RGB delle curve calendariali.
    #"colore_curve_calendariali": (0.15, 0.48, 0.24),
    "colore_curve_calendariali": (0.0, 0.0, 0.0),

    # Colore RGB degli analemmi.
    #"colore_analemma": (0.75, 0.08, 0.60),
    "colore_analemma": (1.0, 0.00, 0.00),

    # Colori RGB per distinguere mezzore e intervalli di
    # cinque minuti quando vengono disegnati più analemmi.
    "colore_analemma_mezzore": (0.10, 0.35, 0.80),
    "colore_analemma_5_minuti": (0.45, 0.45, 0.45),

    # Colore RGB dello gnomone.
    "colore_gnomone": (0.72, 0.72, 0.76),

}


# ============================================================
# CONFIGURAZIONE ORGANIZZATA
# ============================================================

CONFIGURAZIONE = {
    "luogo": {
        "latitudine": PARAMETRI["latitudine"],
        "longitudine": PARAMETRI["longitudine"],
    },
    "quadrante": {
        "inclinazione_nord": PARAMETRI["inclinazione_nord"],
        "inclinazione_est": PARAMETRI["inclinazione_est"],
        "larghezza": PARAMETRI["larghezza"],
        "altezza": PARAMETRI["altezza"],
        "spessore_piastra": PARAMETRI["spessore_piastra"],
    },
    "gnomone": {
        "altezza_punta_nodus_quadrante": PARAMETRI[
            "altezza_punta_nodus_quadrante"
        ],
        "raggio": PARAMETRI["raggio_gnomone"],
        "raggio_punti_riferimento": PARAMETRI[
            "raggio_punti_riferimento_gnomone"
        ],
        "angolo_limite_nodus_rettangolare": PARAMETRI[
            "angolo_limite_nodus_rettangolare"
        ],
        "posizione_punta": {
            "posizione_x": PARAMETRI["posizione_x_punta_gnomone"],
            "posizione_y": PARAMETRI["posizione_y_punta_gnomone"],
        },
    },
    "curve_calendariali": {
        "definizioni": [
            {
                "etichetta": etichetta,
                "mese": mese,
                "giorno": giorno,
                "declinazione": declinazione,
            }
            for etichetta, mese, giorno, declinazione
            in PARAMETRI["definizioni_curve_calendariali"]
        ],
        "campioni": PARAMETRI["campioni_curve"],
        "oltre_illuminazione": PARAMETRI[
            "disegna_curve_oltre_illuminazione"
        ],
    },
    "punti_data": {
        "istanti": PARAMETRI["istanti_da_rappresentare"],
        "diametro": PARAMETRI["diametro_punti_data"],
    },
    "analemma": {
        "abilitato": PARAMETRI["crea_analemma"],
        "per_ogni_ora_illuminata": PARAMETRI[
            "analemma_per_ogni_ora_illuminata"
        ],
        "oltre_illuminazione": PARAMETRI[
            "disegna_analemma_oltre_illuminazione"
        ],
        "ora": None,
        "passo_minuti": PARAMETRI["passo_analemma_minuti"],
        "periodo": PARAMETRI["periodo_analemma"],
    },
    "tempo": {
        "anno": PARAMETRI["anno"],
        "riferimento_orario": PARAMETRI["riferimento_orario"],
        "meridiano_centrale_fuso": PARAMETRI["meridiano_centrale_fuso"],
    },
    "output": {
        "linee_orarie": PARAMETRI["crea_linee_orarie"],
        "piastra": PARAMETRI["crea_piastra"],
        "gnomone": PARAMETRI["crea_gnomone"],
        "riferimento_gnomone": PARAMETRI["crea_riferimento_gnomone"],
    },
    "pdf": {
        "esporta_scala_1_1": PARAMETRI["esporta_pdf_scala_1_1"],
        "percorso": PARAMETRI["percorso_pdf"],
        "margine": PARAMETRI["margine_pdf"],
    },
    "etichette": {
        "descrittive": PARAMETRI["crea_etichette_descrittive"],
        "linee_orarie": PARAMETRI["crea_etichette_ore"],
        "curve_calendariali": PARAMETRI["crea_etichette_curve"],
    },
    "stile": {
        "quota_z_geometrie": PARAMETRI["quota_z_geometrie"],
        "spessore_linee": PARAMETRI["spessore_linee"],
        "spessore_riferimento_gnomone": PARAMETRI[
            "spessore_riferimento_gnomone"
        ],
        "spessore_linee_orarie": PARAMETRI["spessore_linee_orarie"],
        "linee_orarie_tratteggiate": PARAMETRI["linee_orarie_tratteggiate"],
        "limita_linee_orarie_ai_solstizi": PARAMETRI["limita_linee_orarie_ai_solstizi"],
        "tratto_linee_orarie": PARAMETRI["tratto_linee_orarie"],
        "spazio_linee_orarie": PARAMETRI["spazio_linee_orarie"],
        "spessore_analemma": PARAMETRI["spessore_analemma"],
        "margine_etichette": PARAMETRI["margine_etichette"],
        "dimensione_testo": PARAMETRI["dimensione_testo"],
        "dimensione_titolo": PARAMETRI["dimensione_titolo"],
    },
    "diagnostica": {
        "abilitata": PARAMETRI["modalita_diagnostica"],
    },
    "colori": {
        "piastra": PARAMETRI["colore_piastra"],
        "linee_orarie": PARAMETRI["colore_linee_orarie"],
        "mezzogiorno": PARAMETRI["colore_mezzogiorno"],
        "curve_calendariali": PARAMETRI["colore_curve_calendariali"],
        "analemma": PARAMETRI["colore_analemma"],
        "analemma_mezzore": PARAMETRI["colore_analemma_mezzore"],
        "analemma_5_minuti": PARAMETRI["colore_analemma_5_minuti"],
        "gnomone": PARAMETRI["colore_gnomone"],
    },
}

def _unisci_configurazione(base, modifiche):

    risultato = base.copy()

    for nome, valore in modifiche.items():

        if nome not in risultato:
            raise ValueError(
                "Chiave di configurazione non riconosciuta: "
                + nome
            )

        if (
            isinstance(risultato[nome], dict)
            and isinstance(valore, dict)
        ):
            risultato[nome] = _unisci_configurazione(
                risultato[nome],
                valore
            )
        else:
            risultato[nome] = valore

    return risultato


def _appiattisci_configurazione(configurazione):

    luogo = configurazione["luogo"]
    quadrante = configurazione["quadrante"]
    gnomone = configurazione["gnomone"]
    posizione_punta = gnomone["posizione_punta"]
    curve = configurazione["curve_calendariali"]
    punti = configurazione["punti_data"]
    analemma = configurazione["analemma"]
    tempo = configurazione["tempo"]
    output = configurazione["output"]
    pdf = configurazione["pdf"]
    etichette = configurazione["etichette"]
    stile = configurazione["stile"]
    diagnostica = configurazione["diagnostica"]
    colori = configurazione["colori"]

    definizioni_curve_calendariali = [
        (
            voce["etichetta"],
            voce["mese"],
            voce["giorno"],
            voce["declinazione"],
        )
        for voce in curve["definizioni"]
    ]

    return {
        "latitudine": luogo["latitudine"],
        "longitudine": luogo["longitudine"],
        "anno": tempo["anno"],
        "inclinazione_nord": quadrante["inclinazione_nord"],
        "inclinazione_est": quadrante["inclinazione_est"],
        "larghezza": quadrante["larghezza"],
        "altezza": quadrante["altezza"],
        "spessore_piastra": quadrante["spessore_piastra"],
        "posizione_x_punta_gnomone": posizione_punta["posizione_x"],
        "posizione_y_punta_gnomone": posizione_punta["posizione_y"],
        "altezza_punta_nodus_quadrante": gnomone[
            "altezza_punta_nodus_quadrante"
        ],
        "raggio_gnomone": gnomone["raggio"],
        "raggio_punti_riferimento_gnomone": gnomone[
            "raggio_punti_riferimento"
        ],
        "angolo_limite_nodus_rettangolare": gnomone[
            "angolo_limite_nodus_rettangolare"
        ],
        "definizioni_curve_calendariali": definizioni_curve_calendariali,
        "campioni_curve": curve["campioni"],
        "disegna_curve_oltre_illuminazione": curve[
            "oltre_illuminazione"
        ],
        "istanti_da_rappresentare": punti["istanti"],
        "diametro_punti_data": punti["diametro"],
        "crea_analemma": analemma["abilitato"],
        "analemma_per_ogni_ora_illuminata": analemma[
            "per_ogni_ora_illuminata"
        ],
        "disegna_analemma_oltre_illuminazione": analemma[
            "oltre_illuminazione"
        ],
        "ora_analemma": analemma["ora"],
        "passo_analemma_minuti": analemma["passo_minuti"],
        "periodo_analemma": analemma["periodo"],
        "riferimento_orario": tempo["riferimento_orario"],
        "meridiano_centrale_fuso": tempo["meridiano_centrale_fuso"],
        "crea_linee_orarie": output["linee_orarie"],
        "crea_piastra": output["piastra"],
        "crea_gnomone": output["gnomone"],
        "crea_riferimento_gnomone": output["riferimento_gnomone"],
        "esporta_pdf_scala_1_1": pdf["esporta_scala_1_1"],
        "percorso_pdf": pdf["percorso"],
        "margine_pdf": pdf["margine"],
        "crea_etichette_descrittive": etichette["descrittive"],
        "crea_etichette_ore": etichette["linee_orarie"],
        "crea_etichette_curve": etichette["curve_calendariali"],
        "quota_z_geometrie": stile["quota_z_geometrie"],
        "spessore_linee": stile["spessore_linee"],
        "spessore_riferimento_gnomone": stile[
            "spessore_riferimento_gnomone"
        ],
        "spessore_linee_orarie": stile["spessore_linee_orarie"],
        "linee_orarie_tratteggiate": stile["linee_orarie_tratteggiate"],
        "limita_linee_orarie_ai_solstizi": stile["limita_linee_orarie_ai_solstizi"],
        "tratto_linee_orarie": stile["tratto_linee_orarie"],
        "spazio_linee_orarie": stile["spazio_linee_orarie"],
        "spessore_analemma": stile["spessore_analemma"],
        "margine_etichette": stile["margine_etichette"],
        "dimensione_testo": stile["dimensione_testo"],
        "dimensione_titolo": stile["dimensione_titolo"],
        "modalita_diagnostica": diagnostica["abilitata"],
        "colore_piastra": colori["piastra"],
        "colore_linee_orarie": colori["linee_orarie"],
        "colore_mezzogiorno": colori["mezzogiorno"],
        "colore_curve_calendariali": colori["curve_calendariali"],
        "colore_analemma": colori["analemma"],
        "colore_analemma_mezzore": colori["analemma_mezzore"],
        "colore_analemma_5_minuti": colori["analemma_5_minuti"],
        "colore_gnomone": colori["gnomone"],
    }


# ============================================================
# VALIDAZIONE E LETTURA PARAMETRI
# ============================================================

def get_parametri(**modifiche):

    nome_profilo = modifiche.pop("profilo", None)

    if nome_profilo is not None:
        if (
            not isinstance(nome_profilo, str)
            or nome_profilo not in PROFILI
        ):
            raise ValueError(
                "Profilo non valido: %s"
                % nome_profilo
            )

    configurazione_base = CONFIGURAZIONE

    if nome_profilo is not None:
        configurazione_base = _unisci_configurazione(
            configurazione_base,
            PROFILI[nome_profilo]
        )

    nomi_piatti = {
        nome for nome in modifiche
        if nome in PARAMETRI
    }
    nomi_annidati = set(modifiche) - nomi_piatti

    if nomi_piatti and nomi_annidati:
        raise ValueError(
            "Non combinare parametri piatti e configurazione annidata"
        )

    if nomi_piatti:
        if nome_profilo is None:
            p = PARAMETRI.copy()
        else:
            p = _appiattisci_configurazione(
                configurazione_base
            )
        p.update(modifiche)
    else:
        configurazione = _unisci_configurazione(
            configurazione_base,
            modifiche
        )
        p = _appiattisci_configurazione(configurazione)

    # Linee orarie e analemma condividono lo stesso riferimento.
    p["riferimento_analemma"] = p["riferimento_orario"]
    p["riferimento_linee_orarie"] = p["riferimento_orario"]

    if (
        isinstance(p["inclinazione_nord"], bool)
        or not isinstance(p["inclinazione_nord"], (int, float))
        or not -90.0 <= p["inclinazione_nord"] <= 0.0
    ):
        raise ValueError("Inclinazione Nord non valida: usare gradi tra -90 e 0")

    if (
        isinstance(p["inclinazione_est"], bool)
        or not isinstance(p["inclinazione_est"], (int, float))
        or not -180.0 <= p["inclinazione_est"] <= 180.0
    ):
        raise ValueError("Inclinazione Est non valida: usare gradi tra -180 e 180")

    inclinazione_nord = p["inclinazione_nord"]
    inclinazione_est = p["inclinazione_est"]
    p["tipo_quadrante"] = (
        "VERTICALE" if inclinazione_nord == -90.0 else "ORIZZONTALE"
    )
    if inclinazione_nord == -90.0:
        if inclinazione_est == 0:
            orientamento = "SUD"
        elif inclinazione_est == 90:
            orientamento = "EST"
        elif inclinazione_est == -90:
            orientamento = "OVEST"
        elif abs(inclinazione_est) == 180:
            orientamento = "NORD"
        else:
            orientamento = "VERTICALE"
    elif inclinazione_nord == 0 and inclinazione_est == 0:
        orientamento = "ORIZZONTALE"
    else:
        orientamento = "ORIZZONTALE_INCLINATO"
    p["orientamento_quadrante"] = orientamento

    # Coordinate geografiche

    if not -90 < p["latitudine"] < 90:
        raise ValueError("Latitudine non valida")

    if not -180 <= p["longitudine"] <= 180:
        raise ValueError("Longitudine non valida")

    # Dimensioni

    if p["larghezza"] <= 0 or p["altezza"] <= 0:
        raise ValueError("Dimensioni quadrante non valide")

    if p["spessore_piastra"] <= 0:
        raise ValueError("Spessore piastra non valido")

    # Posizione attacco

    if not 0 < p["posizione_x_punta_gnomone"] < 1:
        raise ValueError("Quota attacco orizzontale non valida")

    if not 0 < p["posizione_y_punta_gnomone"] < 1:
        raise ValueError("Quota attacco verticale non valida")

    # Gnomone

    altezza = p["altezza_punta_nodus_quadrante"]
    if (
        isinstance(altezza, bool)
        or not isinstance(altezza, (int, float))
        or altezza <= 0
    ):
        raise ValueError("Altezza punta/nodus non valida")

    if p["raggio_gnomone"] <= 0:
        raise ValueError("Raggio gnomone non valido")

    if p["raggio_punti_riferimento_gnomone"] <= 0:
        raise ValueError("Raggio riferimento gnomone non valido")

    if (
        isinstance(p["angolo_limite_nodus_rettangolare"], bool)
        or not isinstance(
            p["angolo_limite_nodus_rettangolare"],
            (int, float)
        )
        or not 0.0 <= p["angolo_limite_nodus_rettangolare"] <= 90.0
    ):
        raise ValueError(
            "Soglia angolare nodus rettangolare non valida"
        )

    altezza = p["altezza_punta_nodus_quadrante"]
    latitudine = math.radians(p["latitudine"])
    segno_nord = 1.0 if p["latitudine"] >= 0 else -1.0
    asse_terrestre = (
        0.0,
        segno_nord * math.cos(abs(latitudine)),
        math.sin(abs(latitudine)),
    )
    inclinazione = math.radians(-inclinazione_nord)
    est = math.radians(inclinazione_est)
    normale = (
        math.sin(inclinazione) * math.sin(est),
        -math.sin(inclinazione) * math.cos(est),
        math.cos(inclinazione),
    )
    componente_normale = abs(sum(
        asse_terrestre[indice] * normale[indice]
        for indice in range(3)
    ))
    soglia_rettangolare = math.sin(math.radians(
        p["angolo_limite_nodus_rettangolare"]
    ))
    if componente_normale <= soglia_rettangolare:
        p["lunghezza_gnomone"] = altezza
    else:
        p["lunghezza_gnomone"] = altezza / componente_normale
    p["distanza_nodus_parete"] = altezza

    if (
        not isinstance(p["diametro_punti_data"], (int, float))
        or p["diametro_punti_data"] <= 0
    ):
        raise ValueError("Diametro punti non valido")

    if not isinstance(p["istanti_da_rappresentare"], (list, tuple)):
        raise ValueError("Formato istanti_da_rappresentare non valido")

    istanti_verificati = set()

    for voce in p["istanti_da_rappresentare"]:

        if (
            not isinstance(voce, (list, tuple))
            or len(voce) != 4
            or any(not isinstance(valore, int) for valore in voce)
        ):
            raise ValueError(
                "Formato istanti_da_rappresentare non valido: "
                "(mese, giorno, ora, minuto)"
            )

        mese, giorno, ora, minuto = voce

        try:
            data = datetime.date(p["anno"], mese, giorno)
        except ValueError as errore:
            raise ValueError("Data punto non valida") from errore

        if not 0 <= ora <= 23 or not 0 <= minuto <= 59:
            raise ValueError("Ora punto non valida")

        istante = (data, ora, minuto)

        if istante in istanti_verificati:
            raise ValueError("Date punti duplicate")

        istanti_verificati.add(istante)

    # Analemma automatico

    orari_analemma = {

        "SUD": 12.0,
        "EST": 9.0,
        "OVEST": 15.0,
        "VERTICALE": 12.0,
        "NORD": 12.0,
        "ORIZZONTALE": 12.0,
        "ORIZZONTALE_INCLINATO": 12.0,

    }

    if p["ora_analemma"] is None:

        p["ora_analemma"] = orari_analemma[p["orientamento_quadrante"]]

    if (
        isinstance(p["ora_analemma"], bool)
        or not isinstance(p["ora_analemma"], (int, float))
        or not 0 <= p["ora_analemma"] < 24
    ):
        raise ValueError("Ora analemma non valida")

    # Campionamento

    if (
        not isinstance(p["campioni_curve"], int)
        or p["campioni_curve"] < 20
    ):
        raise ValueError("Campioni curve insufficienti")

    if not isinstance(p["anno"], int) or not 1 <= p["anno"] <= 9999:
        raise ValueError("Anno non valido")

    if not isinstance(p["disegna_curve_oltre_illuminazione"], bool):
        raise ValueError("Estensione curve non valida")

    if not isinstance(p["crea_analemma"], bool):
        raise ValueError("Parametro crea_analemma non valido")

    if not isinstance(p["crea_linee_orarie"], bool):
        raise ValueError("Parametro crea_linee_orarie non valido")

    if not isinstance(p["analemma_per_ogni_ora_illuminata"], bool):
        raise ValueError("Parametro analemma_per_ogni_ora_illuminata non valido")

    if not isinstance(p["disegna_analemma_oltre_illuminazione"], bool):
        raise ValueError("Parametro disegna_analemma_oltre_illuminazione non valido")

    if p["periodo_analemma"] not in (
        "anno_intero",
        "solstizio_invernale_estivo",
        "solstizio_estivo_invernale"
    ):
        raise ValueError("Periodo analemma non valido")

    if p["passo_analemma_minuti"] not in (60, 30, 5):
        raise ValueError(
            "Passo analemma ammesso: 60, 30 oppure 5 minuti"
        )

    if not isinstance(p["crea_etichette_descrittive"], bool):
        raise ValueError(
            "Parametro crea_etichette_descrittive non valido"
        )

    if not isinstance(p["crea_gnomone"], bool):
        raise ValueError("Parametro crea_gnomone non valido")

    if not isinstance(p["crea_riferimento_gnomone"], bool):
        raise ValueError(
            "Parametro crea_riferimento_gnomone non valido"
        )

    if not isinstance(p["esporta_pdf_scala_1_1"], bool):
        raise ValueError("Parametro esporta_pdf_scala_1_1 non valido")

    if (
        not isinstance(p["percorso_pdf"], str)
        or not p["percorso_pdf"].strip()
    ):
        raise ValueError("Parametro percorso_pdf non valido")

    if (
        not isinstance(p["margine_pdf"], (int, float))
        or p["margine_pdf"] < 0
    ):
        raise ValueError("Margine PDF non valido")

    if not isinstance(p["crea_etichette_ore"], bool):
        raise ValueError("Parametro crea_etichette_ore non valido")

    if not isinstance(p["crea_etichette_curve"], bool):
        raise ValueError("Parametro crea_etichette_curve non valido")

    if not isinstance(p["modalita_diagnostica"], bool):
        raise ValueError("Parametro modalita_diagnostica non valido")

    if (
        not isinstance(p["margine_etichette"], (int, float))
        or p["margine_etichette"] < 0
    ):
        raise ValueError("Margine etichette non valido")

    for nome in ("dimensione_testo", "dimensione_titolo"):

        if (
            not isinstance(p[nome], (int, float))
            or p[nome] <= 0
        ):
            raise ValueError("Dimensione testo non valida: " + nome)

    if not isinstance(p["limita_linee_orarie_ai_solstizi"], bool):
        raise ValueError(
            "limita_linee_orarie_ai_solstizi deve essere True o False"
        )

    for nome in ("tratto_linee_orarie", "spazio_linee_orarie"):

        if (
            not isinstance(p[nome], (int, float))
            or p[nome] <= 0
        ):
            raise ValueError("Tratteggio non valido: " + nome)

    for nome in (
        "spessore_linee",
        "spessore_riferimento_gnomone",
        "spessore_linee_orarie",
        "spessore_analemma"
    ):

        if (
            not isinstance(p[nome], (int, float))
            or p[nome] <= 0
        ):
            raise ValueError("Spessore non valido: " + nome)

    if (
        not isinstance(p["meridiano_centrale_fuso"], (int, float))
        or not -180 <= p["meridiano_centrale_fuso"] <= 180
    ):
        raise ValueError("Meridiano di riferimento non valido")

    # Verifica date

    if not p["definizioni_curve_calendariali"]:
        raise ValueError("Specificare almeno una curva calendariale")

    date_verificate = set()

    for voce in p["definizioni_curve_calendariali"]:

        if len(voce) == 3:
            etichetta, mese, giorno = voce
            declinazione_gradi = None

        elif len(voce) == 4:
            (
                etichetta,
                mese,
                giorno,
                declinazione_gradi
            ) = voce

        else:
            raise ValueError("Formato definizioni_curve_calendariali non valido")

        if not isinstance(etichetta, str) or not etichetta.strip():
            raise ValueError("Etichetta curva non valida")

        data = datetime.date(
            p["anno"],
            mese,
            giorno
        )

        if data in date_verificate:
            raise ValueError("Date curve duplicate")

        date_verificate.add(data)

        if (
            declinazione_gradi is not None
            and not isinstance(
                declinazione_gradi,
                (int, float)
            )
        ):
            raise ValueError(
                "Declinazione curva non valida"
            )

    # Equazione del tempo

    if p["riferimento_orario"] not in (
        "solare_medio_locale",
        "CET",
        "CEST"
    ):

        raise ValueError("Riferimento orario non valido")

    colori = (
        "colore_piastra",
        "colore_linee_orarie",
        "colore_mezzogiorno",
        "colore_curve_calendariali",
        "colore_analemma",
        "colore_analemma_mezzore",
        "colore_analemma_5_minuti",
        "colore_gnomone"
    )

    for nome in colori:

        colore = p[nome]

        if (
            not isinstance(colore, (tuple, list))
            or len(colore) != 3
            or any(
                not isinstance(componente, (int, float))
                or not 0 <= componente <= 1
                for componente in colore
            )
        ):
            raise ValueError("Colore non valido: " + nome)

    return p


def profili_disponibili():

    return tuple(PROFILI)


def stampa_parametri(**modifiche):

    nome_profilo = modifiche.pop("profilo", None)

    if (
        nome_profilo is not None
        and nome_profilo not in PROFILI
    ):
        raise ValueError(
            "Profilo non valido: %s"
            % nome_profilo
        )

    configurazione = _unisci_configurazione(
        CONFIGURAZIONE,
        PROFILI.get(nome_profilo, {}) if nome_profilo else {}
    )

    configurazione = _unisci_configurazione(
        configurazione,
        modifiche
    )

    pprint(configurazione, sort_dicts=False)
