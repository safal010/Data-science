data_pack = int(input("Enter your data pack: "))
daily_use = int(input("Enter your daily use: "))
Days = int(data_pack / daily_use)
print ("The pack lasts ",Days,"full days")
last_day = data_pack - (daily_use * Days)
print ("Data left on the last day: ",last_day,"MB")
GB_data = data_pack / 1024
print ("Pack size in GB: ",GB_data)
print(round(GB_data,2))