import logging

#Configure logging
logging.basicConfig(
    level=logging.INFO, # Could be defut in dev
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers= [
        logging.FileHandler("app.log"), #logs to a file
        logging.StreamHandler() #logs to console
    ]
)
logger = logging.getLogger(__name__)