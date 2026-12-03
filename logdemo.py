import logging

logging.basicConfig(
    filename ="pipeline.log",
    level=logging.DEBUG,
    format="%(asctime)s %(levelname)s %(message)s",
)

logging.info("Pipeline started")
logging.warning("Row 5 had a missing value")
logging.error("Could not reach the API")
logging.debug("This will not show")