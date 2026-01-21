length_str = input("Enter the length of the fish in centimeters: ")
length = float(length_str)
if(length) < 42:
    print("Put the fish back")
    difference = 42 - length
    print("The fish is " + str(difference) +"cm below the size")
else:
    print("The fish is okay to be caught")