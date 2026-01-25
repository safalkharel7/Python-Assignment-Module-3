length_str = input("Enter the length of the fish in centimeters: ")
length = float(length_str)
if(length) < 40:
    print("Put the fish back")
    difference = 40.00 - length
    print(f"The fish is {difference:.2f} cm below the size")
else:
    print("The fish is okay to be caught")