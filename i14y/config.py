import os
from pathlib import Path
from typing import Optional

###########################################
#Harvesting FILE 
###########################################

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
HARVEST_DATA_PATH = DATA_DIR / "processed" / "datasets.json"
PUBLIC_SERVICES_DATA_PATH = DATA_DIR / "publicservices" / "publicservices.json"

# Schlüssel: dct:identifier der Datensätze. Ein leeres Dictionary übermittelt nichts.
# Werte: None für alle Distributionen, set() für keine oder eine Menge ihrer dct:identifier.
# Beispiel:
# "FSVO_D00042": {  # Antibiotikaeinsatz in der Veterinärmedizin
#     "FSVO_D00042_1",  # 7001_Übersicht Registrierte Tierarztpraxen
#     "FSVO_D00042_3",  # 7005a_Rezepte_Liste
# },
I14Y_DATASET_DISTRIBUTIONS: dict[str, Optional[set[str]]] = {
    "FSVO_D00001": {  # Kontrollergebnisse der kantonalen Lebensmittelkontrolle (Prozesskontrolle)
        "FSVO_D00001_1",  # Lebensmittelkontrolle
    },
    #"FSVO_D00002": set(),  # Risikobewertung von Pflanzenschutzmittel
    "FSVO_D00003": set(),  # Meldungen an RASFF Kontaktpunkt BLV
    "FSVO_D00004": set(),  # Ergebnisse der öffentlich rechtlichen Milchprüfung
    #"FSVO_D00006": set(),  # IBR/EBL ML Stichprobe
    #"FSVO_D00007": set(),  # Zulassung von Pflanzenschutzmittel
    #"FSVO_D00008": {  # Stalleinrichtungen
    #    "FSVO_D00008_1",  # Stalleinrichtungen und Aufstallungssysteme
    #},
    #"FSVO_D00009": set(),  # Früherkennung kleiner Beutekäfer (Apinella)
    "FSVO_D00011": {  # Nährwertdaten
        "FSVO_D00011_1",  # Nährwerte von Lebensmitteln
    },
    #"FSVO_D00012": set(),  # Laborergebnisse Antibiotikaresistenzmonitoring
    #"FSVO_D00017": set(),  # IBR/EBL NML Stichprobe
    #"FSVO_D00018": set(),  # Vertriebsdaten von Antibiotika
    #"FSVO_D00019": {  # Moderhinkestatus
    #    "FSVO_D00019_1",  # Schweizweite Bekämpfung der Moderhinke bei Schafen
    #},
    #"FSVO_D00020": {  # Risikobasierte Importkontrollen von Lebensmitteln und Gebrauchsgegenständen
    #    "FSVO_D00020_1",  # Kontrollen bei der Einfuhr von tierischen Lebensmitteln aus Drittstaaten
    #},
    #"FSVO_D00022": {  # Bovine viral diarrhea (BVD)
    #    "FSVO_D00022_26",  # BVD-Ampel
    #},
    "FSVO_D00023": set(),  # Kontrollen der Lebensmittelhygiene tierischer Herkunft
    "FSVO_D00028": {  # Ergebnisse der Fleischkontrolle
        "FSVO_D00028_1",  # Fleischkontrollstatistik
    },
    "FSVO_D00029": {  # Betriebsbewilligungen von Lebensmittelunternehmen
        "FSVO_D00029_2",  # Lebensmittelbetriebe
    },
    # "FSVO_D00030": {  # Tierversuchsstatistik
    #     "FSVO_D00030_1",  # Tierversuche: Tierversuchsstatistik
    # },
    # "FSVO_D00031": set(),  # Tierseuchendiagnostik (aRes-DB)
    # "FSVO_D00033": {  # Tierseuchenmeldungen (InfoSM)
    #     "FSVO_D00033_1",  # Tierseuchenmeldungen in der Schweiz
    # },
    # "FSVO_D00035": {  # Pflanzenschutzmittelverzeichnis
    #     "FSVO_D00035_1",  # Pflanzenschutzmittelverzeichnis
    # },
    # "FSVO_D00036": set(),  # Einfuhr und Ausfuhrbewilligungen im Bereich Tiergesundheit und Lebensmittel
    # "FSVO_D00037": set(),  # Bewilligung Ausbildung (SKN und FBA)
    "FSVO_D00038": {  # Monitoringprogramm Pestizidrückstände
        "FSVO_D00038_1",  # Rückstände von Pflanzenschutzmitteln in Lebensmitteln
    },
    "FSVO_D00040": set(),  # Rückstände und Fremdstoffe in tierischen Lebensmitteln (NFUP Schweiz)
    # "FSVO_D00042": {  # Antibiotikaeinsatz in der Veterinärmedizin
    #     "FSVO_D00042_8",  # Antibiotikaeinsatz in der Veterinärmedizin
    # },
    # "FSVO_D00043": set(),  # Einfuhr von Tierarzneimittel
    "FSVO_D00046": {  # Laborergebnisse der kantonalen Lebensmittelkontrolle (Produktkontrolle)
        "FSVO_D00046_1",  # Lebensmittelkontrolle
    },
    # "FSVO_D00048": set(),  # Brucellose Stichprobe
}
# Studiendaten werden über einen eigenen harvester direkt vom studydata-repository
# an i14y übermittelt. Daher werden sie hier nicht berücksichtigt.

###########################################
# I14Y API configuration
###########################################

API_BASE_URLS = {
    "ABN": "https://api-a.i14y.admin.ch/api/partner/v1/",
    "PROD": "https://api.i14y.admin.ch/api/partner/v1/",
}
API_BASE_URL = API_BASE_URLS[os.environ.get("I14Y_ENVIRONMENT", "ABN")]

# Organization settings
ORGANIZATION_ID = "CH_BLV"
DEFAULT_PUBLISHER = {
    "identifier": ORGANIZATION_ID
}


