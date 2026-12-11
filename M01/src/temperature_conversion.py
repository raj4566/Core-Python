# TODO: Define the celsius to fahrenheit function that takes a temperature in Celsius and returns it in
def celsius_to_fahrenheit(celsius):
    return(celsius*9/5)+ 32
# TODO: Define the fahrenheit_to_celsius function that takes a temperature in Fahrenheit and returns it
def fahrenheit_to_celsius(fahrenheit) :
    return (fahrenheit-32)*5/9
# TODO: Define the celsius_to_kelvin function that takes a temperature in Celsius and returns it in Kelvi
def celsius_to_kelvin(celsius):
    return celsius + 273.15
# TODO: Prompt the user to enter a temperature in Celsius and store it in celsius_temp
celsius_temp = float(input())

# TODO: Call each function with celsius_temp as an argument and print the result
fahrenheit_temp = celsius_to_fahrenheit(celsius_temp)
kelvin_temp = celsius_to_kelvin(celsius_temp)

print("Temperature in Fahrenheit:" , fahrenheit_temp)
print("Temperature in Kelvin:" , kelvin_temp)