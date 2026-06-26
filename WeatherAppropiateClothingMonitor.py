# Asks the user to input the current temperature
temperature = int(input("Enter the current temperature at your place: ")) 

# Suggests the appropriate clothing wear based on the temperature
if temperature <= 10:
    print("It's quite cold! Wear a lightweight jacket and jeans.")
elif temperature <= 20:
    print("It's warm! Wear lightclothes such as: t-shirts and shorts or a pant as you wish.")
else:
    print("If the temperature is above 20 degrees, it's very hot! So wear very light clothes and have a water bottle with you.")