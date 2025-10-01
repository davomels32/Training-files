guest = input ("Are you on the guest list? ")
present = input("Do you have a present? ").capitalize()
if guest == "yes" or present == "yes":
    print ("You can go to th party")
else:
    print ("You are not allowed in this party! ")


test_score = float (input("ENter your test score: "))
pending = input('Do you have a pending assignment? ').capitalize()
if test_score >= 70 and pending == "no":
    print ("They are doing well in class")
else:
    print ("They are not doing well in class")