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
    "FSVO_D00001": None,
    "FSVO_D00042": None,
}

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


