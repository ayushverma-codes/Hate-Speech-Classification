import logging
import os
from entity.config_entity import LoggerConfig

class Logger:
    def __init__(self):
        config = LoggerConfig()
        self.log_file_path = config.LOG_FILE_PATH

        # Ensure the log directory exists
        os.makedirs(os.path.dirname(self.log_file_path), exist_ok=True)

        # Create a logger
        self.logger = logging.getLogger("PipelineLogger")
        self.logger.setLevel(logging.INFO)

        # Avoid duplicate handlers if logger is reused
        if not self.logger.handlers:
            # File handler
            file_handler = logging.FileHandler(self.log_file_path)
            file_handler.setLevel(logging.INFO)

            # Console handler (optional, for dev visibility)
            console_handler = logging.StreamHandler()
            console_handler.setLevel(logging.INFO)

            # Formatter
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S'
            )
            file_handler.setFormatter(formatter)
            console_handler.setFormatter(formatter)

            # Add handlers
            self.logger.addHandler(file_handler)
            self.logger.addHandler(console_handler)

    def get_logger(self):
        return self.logger



"""
# Usage example - 

from logger import Logger

logging = Logger().get_logger()

logging.info("Data ingestion started.")
logging.error("Something went wrong.")

"""