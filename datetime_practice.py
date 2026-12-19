from datetime import datetime, timedelta


'''
# 1. Present date & time (ETL load timestamp laaga)
now = datetime.now()
print("Raw now:", now)

# 2. strftime -> Date ni clean string ga marchadam (Format)
clean_ts = now.strftime("%Y-%m-%d %H:%M:%S")
file_date = now.strftime("%Y%m%d")
print("SQL style timestamp:", clean_ts)
print("Filename style:", f"orders_{file_date}.csv")

# 3. strptime -> Raw text string ni real Date ga marchadam (Parse)
raw_date_str = "15-12-2026"
order_date = datetime.strptime(raw_date_str, "%d-%m-%Y")
print("Parsed date object:", order_date)
print("Year:", order_date.year, "| Month:", order_date.month)

# 4. Date math (days difference & timedelta)
days_ago = (now - order_date).days
delivery_due = order_date + timedelta(days=7)
print("Order enni days back:", days_ago)
print("7 days tarvata:", delivery_due.strftime("%Y-%m-%d"))

'''

today = datetime.now()  #datetime.now() will fetch the current date and time from our laptop
print(today.year)
print(today.month)
print(today.day)

#strptime() will parse our text format into date, like Parse means it reads the string
#strptime() -> str -> p = parse -> date
text_date = "2026-12-19"
change_date = datetime.strptime(text_date,"%Y-%m-%d")
print(change_date)
print(change_date.year)
print(change_date.month)
print(change_date.day)

#strftime() will format the date format into text format for file output
getdate = change_date.strftime("%Y/%m/%d")
print(getdate)
print(type(getdate))


order_str = "2026-12-10"
order_date = datetime.strptime(order_str,"%Y-%m-%d")


#.days ante only days difference isthundhi , .days thisesthe days pakkana time kuda include chesthundhi
print((today - order_date).days)


#Time delta anedhi oka dates nundi future or past date ni add or minus cheyadaniki help avuthundhi
#days=7 ante ippudu ikkada manam 7 days add chesthunnam ani, ila rasthe confusion undadhu, and hours seconds ani kuda ivvochu pakkana
delivery_date = order_date + timedelta(days=7)
print(delivery_date)

order_date_diff = order_date - timedelta(days=7)
print(order_date_diff)

final_op = delivery_date.strftime("%Y-%m-%d")
print(final_op)
print(type(final_op))