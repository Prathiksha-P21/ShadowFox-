Australia=["Sydney","Melbourne","Brisbane","Perth"]
UAE=["Dubai","Abu Dhabi","Sharjah","Ajman"]
India=["Mumbai","Bangalore","Chennai","Delhi"]
city1=input("Enter the  first city name:")
city2=input("Enter the second city name:")
if city1 in India and city2 in India:
    print("Both cities are in India")
elif city1 in Australia and city2 in Australia:
    print("Both cities are in Astralia")
elif city1 in UAE and city2 in UAE:
    print("Both cities are in UAE")
else:
    print("They don't belong to the same country")