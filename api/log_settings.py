import logging
from opensearchpy import OpenSearch
from pythonjsonlogger import jsonlogger
from opensearch_client import client as os_client


class OpenSearchHandler(logging.Handler):
    def __init__(self, index_name: str):
        super().__init__()
        # self.client = client
        self.index_name = index_name

    def emit(self, record):
        log_message = self.format(record)
        try:
            os_client.index(index=self.index_name, body=log_message)
        except Exception as e:
            print(f"Failed to send logs {e}")


os_handler = OpenSearchHandler("fastapi-logs")
os_handler.setFormatter(jsonlogger.JsonFormatter())

logger = logging.getLogger("app")
logger.setLevel(logging.INFO)

log_handler = logging.StreamHandler()
log_handler.setFormatter(jsonlogger.JsonFormatter())
logger.addHandler(log_handler)
logger.addHandler(os_handler)


