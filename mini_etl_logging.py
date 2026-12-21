import logging


raw_orders = [
    {"order_id": 101, "customer": "Ravi", "amount": 500},
    {"order_id": 102, "customer": "Anu", "amount": -150},
    {"order_id": 103, "customer": "Kiran", "amount": "N/A"},
    {"order_id": 104, "customer": None, "amount": 800},
    {"order_id": 105, "customer": "Meena", "amount": 1200},
    {"order_id": 106, "customer": "Vijay", "amount": None},
]

logging.basicConfig(
    level = logging.INFO,
    filename = 'ETL_orders.log',
    filemode = "w",
    format = "%(asctime)s | %(levelname)s | %(message)s"
)

logging.info("6 raw records are there")

valid_orders = []

warning_count = 0

error_count = 0

for order in raw_orders:
    logging.debug("debug message")
    if order["customer"] is None:
        logging.warning(f"order {order['order_id']} customer missing")
        warning_count += 1
        continue
    if order["amount"] is None:
        logging.warning(f"order {order['order_id']} amount missing")
        warning_count += 1
        continue
    try:
        amount = int(order["amount"])
    except Exception:
        logging.exception(f"order {order['order_id']} is invalid amount")
        error_count += 1
        continue
    if amount <= 0:
        logging.warning(f"order {order['order_id']} invalid negative/zero amount")
        warning_count += 1
        continue

    valid_orders.append(order)

logging.info(
    f"Summary -> valid: {len(valid_orders)}, warnings: {warning_count}, errors: {error_count}"
)


