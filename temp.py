import os

# Get the CELSIUS environment variable; default to 0 if not set
celsius_str = os.environ.get('CELSIUS', '0')

try:
    celsius = float(celsius_str)
    fahrenheit = (celsius * 9/5) + 32
    print("Temperature in Fahrenheit:", fahrenheit)
except ValueError:
    print(f"Invalid CELSIUS value: {celsius_str}")
