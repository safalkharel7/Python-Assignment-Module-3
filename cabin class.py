Cabinclass1 = "LUX"
Cabinclass2 = "A"
Cabinclass3 = "B"
Cabinclass4 = "C"
Cabinclass = input("Enter the Cabin class: ")
if Cabinclass == Cabinclass1:
    print("upper-deck cabin with a balcony.")
elif Cabinclass == Cabinclass2:
    print("above the car deck, equipped with a window.")
elif Cabinclass == Cabinclass3:
    print("windowless cabin above the car deck.")
elif Cabinclass == Cabinclass4:
    print("windowless cabin below the car deck.")
else:
    print("Invalid cabin class.")


