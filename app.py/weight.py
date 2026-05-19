weight = input("Enter your weight: ")
unit = input("kg or lbs? ")
if unit == "kg":
    weight_in_kg = float(weight)
    weight_in_kg = weight_in_kg * 2.20462
    print("Your weight in kilograms is:", weight_in_kg)
elif unit == "lbs":
    weight_in_lbs = float(weight)
    weight_in_lbs = weight_in_lbs / 2.20462
    print("Your weight in pounds is:", weight_in_lbs)
else:
    print("Invalid unit. Please enter 'kg' or 'lbs'.")  