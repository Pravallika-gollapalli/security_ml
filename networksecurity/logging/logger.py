import logging
import os
os 
from datetime import datetime


LOG_FILE = f"log_{datetime.now().strftime('%m-%d-%Y_%H-%M-%S')}.log"

package_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
log_paths = os.path.join(package_path, "exception")
os.makedirs(log_paths, exist_ok=True)

LOG_FILE_PATH = os.path.join(log_paths, LOG_FILE)

logging.basicConfig(
    filename = LOG_FILE_PATH,
    format = '%(asctime)s - %(levelname)s - %(message)s',
    level = logging.DEBUG

)
