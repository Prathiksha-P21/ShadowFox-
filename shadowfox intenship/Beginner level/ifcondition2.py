Australia=["Sydney","Melbourne","Brisbane","Perth"]
UAE=["Dubai","Abu Dhabi","Sharjah","Ajman"]
India=["Mumbai","Bangalore","Chennai","Delhi"]
city=input("Enter the city name:")
if city in Australia:
    print("The city belongs to Australia")
elif city in UAE:
    print("The city belongs to UAE")
elif city in India:
    print("The city belongs India")
else:
    print("City not found in the list")