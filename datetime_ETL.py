from datetime import datetime, timedelta

today = datetime.now()

order_dates = ["10/12/2026", "14/12/2026", "18/12/2026", "19/12/2026"]

for order in order_dates:
    cleaned_date = datetime.strptime(order, "%d/%m/%Y")
    date_diff = (today - cleaned_date).days
    if date_diff > 3:
        file_date = cleaned_date.strftime("%Y/%m/%d")
        expected_delivery_date = cleaned_date + timedelta(days=7)
        str_exp_date = expected_delivery_date.strftime("%Y/%m/%d")
        print(f"{file_date} | {date_diff} days old | delivery: {str_exp_date}")



