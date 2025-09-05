import logging
import os
from dotenv import load_dotenv

logger = logging.getLogger("misc-utils")

def set_env():
    load_dotenv()  # support local dev
    additional_path = "/opt/app/secrets/.env" # support wcnp
    if os.path.isfile(additional_path):
        load_dotenv(dotenv_path=additional_path, override=True)
