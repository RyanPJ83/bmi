h = input('please input height (m)')
w = input('please input weight (kg)')
h = float(h)
w = float(w)
bmi = w / h / h
print('bmi:', bmi)
if bmi < 18.5:
	print('thin')
elif bmi >= 18.5 and bmi < 24:
	print('moderate')
elif bmi >= 24 and bmi < 27:
	print('chubby')
else:
	print('fat')