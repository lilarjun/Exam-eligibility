user_input = input("Do you have a medical cause?")
if user_input.lower() == "yes":
    print("You can take the exam")
else:
    attendance_rate = int(input("What is your attendance rate?"))
    if attendance_rate >= 75:
        print("You can take the exam")
    else:
        print("You cannot take this exam")