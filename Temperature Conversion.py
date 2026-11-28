#as the opening of temperature conversion program
print("yo wuzzup welcome to temperature conversion program ")

#main machine of temperature conversion

#1st loop to ask for temperature value
while True:
    
    #if you input invalid temperature, it will give a warning and restart the program. Use try except function, bcs its containing spesific exceptions
    try:
        your_temperature = float(input("please enter your temperature: "))
        break
    except ValueError:
        print("masukkin yg bener nape lu ora jelas bat")
        your_temperature = float(input("please enter your temperature:"))
        continue        

#2nd loop to ask for unit of temperature
while True:

    #asking about the unit of the temperature
    your_unit_temperature = input("is it in Celsius, Fahrenheit, or Kelvin? (C/F/K): ")
    #if the unit is not valid, it will give a warning and restart the program
    if your_unit_temperature not in ["C", "F", "K"]:
        print("masukkin yg bener nape lu ora jelas bat")
        continue
    else:
        break
    

#3rd loop to validate and convert the unit

while True:
        #validating and converting the unit
    if your_unit_temperature == "C": 
        #if its convert to fahrenheit
        Fahrenheit = round(((your_temperature) * 9/5) + 32,2)
        print(f"your temperature in Fahrenheit is {Fahrenheit} F")
        #if its convert to kelvin
        Kelvin = round((your_temperature + 273.15),2)
        print(f"your temperature in Kelvin is {Kelvin} K")

    elif your_unit_temperature == "F":
        #convert to celsius
        Celsius = round((your_temperature - 32) *5/9 ,2)
        print(f"your temperature in Celsius is {Celsius} C")
        #convert to kelvin
        Kelvin = round(((your_temperature - 32) *5/9) + 273.15,2)
        print(f"your temperature in Kelvin is {Kelvin} K")

    elif your_unit_temperature == "K":
        #convert to celsius
        Celsius = round((your_temperature + 273.15) ,2)
        print(f"your temperature in Celsius is {Celsius} C")
        #convert to fahrenheit
        Fahrenheit = round(((your_temperature-273) * 9/5) + 32,2)
        print(f"your temperature in Fahrenheit is {Fahrenheit} F")
        
    #restart the program
    restart = input("do u want to convert again? (yes/no)")
    
    if restart == 'yes':
        print('aight lets go')
        #1st loop again
        while True:
            #try:
            try:
                your_temperature = float(input("please enter your temperature: "))
                break
            except ValueError:
                print("masukkin yg bener nape lu ora jelas bat")
                your_temperature = float(input("please enter your temperature:"))
                continue        

        #2nd loop again
        while True:

            #asking about the unit of the temperature
            your_unit_temperature = input("is it in Celsius, Fahrenheit, or Kelvin? (C/F/K): ")
            #if the unit is not valid, it will give a warning and restart the program
            if your_unit_temperature not in ["C", "F", "K"]:
                print("masukkin yg bener nape lu ora jelas bat")
                continue
            else:
                break
    else:
        print('aight thanks SO MUCH 🙌')
        break


