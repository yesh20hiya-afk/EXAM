atten = int(input("Is your attendance above 75%? (Y for Yes, N for No): "))
medical = (input("Do you have any medical issues? (Y for Yes, N for No): "))

if medical == "Y":
    print("You are allowed to sit for the exam.")

else:
    if atten >= 75:
        print("You are allowed to sit for the exam.")
        
    else: print("You are not allowed to sit for the exam.")
