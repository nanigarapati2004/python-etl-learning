import logging


logging.basicConfig(
    level=logging.INFO,
    filename = 'pipeline.log',
    filemode = "a",
    format = "%(asctime)s | %(levelname)s | %(message)s"
)


try:
    int("srikanth")
except Exception:
    logging.exception("Debugging")


logging.info("...")