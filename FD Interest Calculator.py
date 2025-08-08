name=str(input('Enter Account Holder Name: '))
amount=float(input('Enter FD Amount(LKR): '))
period=int(input('Enter Period(years): '))

if period >=20:
	annual_interest=18
elif period>=15:
	annual_interst=12
elif period>=8:
	annual_interest=9
else:
	annual_interest=4

#prt=amount*rate*period

interest= amount* annual_interest * period/100
new_amount= amount+interest
print("\n---Details---")
print("Name:", name)
print("Amount:",amount,"(LKR)")
print("Annual_interest after", period,"years:",annual_interest,"%")
print("Amount after interest:",new_amount)