gender1= "Female"
gender2= "Male"
gender = input("Please enter your biological gender: ")
hemoglobin = input("Please enter your hemoglobin value (in g/l): ")
hemoglobin = float(hemoglobin)
if gender == "Female":
    if hemoglobin >= 117 and hemoglobin <= 155:
        print("Your hemoglobin value is normal")
    if hemoglobin > 155:
            print("Your hemoglobin value is too high")
    if hemoglobin < 117:
            print("Your hemoglobin value is too low")
if gender == "Male":
    if hemoglobin >= 134 and hemoglobin <= 167:
        print("Your hemoglobin value is normal")
    if hemoglobin > 167:
        print("Your hemoglobin value is too high")
    if hemoglobin < 134:
        print("Your hemoglobin value is too low")