#Scholarship Eligibility Checker
dep=(input('Enter your department:'))
print('Total scolarship available:150000')
gpa=float(input('Enter your GPA:'))
fees=float(input('Enter your fees:'))
scholar=150000
if dep=='Science':
    if gpa>=3.8:
        t_fees=500
        print('Congrats!..you get full scholarship','\nTotal fees:',t_fees)
    elif gpa>=3.5 and gpa<3.8:
        t_fees=fees-scholar
        print('Total fees:',t_fees)
    elif gpa<3.5:
        print('Sorry!...you are not eligible for the scholarship')
else:
    print('Department not eligible for scholarship')
if dep=='Arts':
    if gpa>=3.9:
        t_fees=300
        print('Congrats!..you get full scholarship','\nTotal fees:',t_fees)
    elif gpa>=3.6 and gpa<3.9:
        t_fees=fees-scholar
        print('Total fees:',t_fees)
    elif gpa<3.6:
        print('Sorry!...you are not eligible for the scholarship')
else:
    print('Department not eligible for scholarship')
