
with open("app_logs.txt" , "w") as file:
    file.write("INFO: User 101 logged in\nERROR: Payment failed for order 501\nINFO: Product viewed\nERROR: Database timeout\nWARNING: High memory usage")

with open("app_logs.txt", "r") as file:
    data=file.readlines()


error_log=[]

for line in data:
    if "ERROR" in line:
        error_log.append(line)

print(error_log)


with open("error_logs.txt","w") as output_file:
    for err in error_log:
        output_file.write(err)