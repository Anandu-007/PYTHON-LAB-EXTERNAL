import re

email=input("Enter the email:")
if re.fullmatch(r"[A-Za-z0-9#%!]+@[A-Za-z#$]+\.[A-Za-z]{2,}",email):
    print("Valid email")
else:
    print("Invalid email")

number=input("Enter 10 digit phone number:")
if re.fullmatch(r"[6-9][0-9]{9}",number):
    print("Valid phone number")
else:
    print("Invalid phone number")

id=input("Enter the transaction id:")
ids=re.findall(r"TXN[0-9]+",id)
if len(ids) == 0:
    print("No ids")
else:
    print("Transaction ids are:",ids)
