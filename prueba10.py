# Rewrite your pay computation to give the employee 1.5 times 
# the hourly rate for hours worked...

sh = input("Enter Hours: ")
sr = input("Enter Rate: ")
fh = float(sh)
fr = float(sr)
try:
    fh = float(sh)
    fr = float(sr)
except:
    print("Error, please enter numeric input")
    quit()
    
print(fh, fr)
if fh > 40 :
    print("Overtime")
    reg = fr * fh
    otp = (fh - 40.0) * (fr * 0.5)
    print(reg,otp)
    xp = reg + otp
else:
    print("REgular Time")
xp = fh * fr
print("Pay:", xp)
#####################################################################



