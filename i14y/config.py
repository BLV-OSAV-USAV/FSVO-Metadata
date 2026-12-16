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
# Beispiel: "FSVO_D00042": {"FSVO_D00042_1", "FSVO_D00042_3"},
I14Y_DATASET_DISTRIBUTIONS: dict[str, Optional[set[str]]] = {
    "FSVO_D00001": {"FSVO_D00001_1"},
    "FSVO_D00002": set(),
    "FSVO_D00003": set(),
    "FSVO_D00004": set(),
    "FSVO_D00006": set(),
    "FSVO_D00007": set(),
    "FSVO_D00008": {"FSVO_D00008_1"},
    "FSVO_D00009": set(),
    "FSVO_D00011": {"FSVO_D00011_1"},
    "FSVO_D00012": set(),
    "FSVO_D00017": set(),
    "FSVO_D00018": set(),
    "FSVO_D00019": {"FSVO_D00019_1"},
    "FSVO_D00020": {"FSVO_D00020_1"},
    "FSVO_D00022": {"FSVO_D00022_26"},
    "FSVO_D00023": set(),
    "FSVO_D00028": {"FSVO_D00028_1"},
    "FSVO_D00029": {"FSVO_D00029_2"},
    "FSVO_D00030": {"FSVO_D00030_1"},
    "FSVO_D00031": set(),
    "FSVO_D00033": {"FSVO_D00033_1"},
    "FSVO_D00035": {"FSVO_D00035_1"},
    "FSVO_D00036": set(),
    "FSVO_D00037": set(),
    "FSVO_D00038": {"FSVO_D00038_1"},
    "FSVO_D00040": set(),
    "FSVO_D00042": {"FSVO_D00042_8"},
    "FSVO_D00043": set(),
    "FSVO_D00046": {"FSVO_D00046_1"},
    "FSVO_D00048": set(),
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


