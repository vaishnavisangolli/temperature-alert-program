


temperature = float(input("Enter temperature in Celsius: "))


if temperature <= 30:
    status = "Normal"
else:
    status = "Hot"

print(f"Temperature: {temperature}Celsius")
print(f"Status:{status}")