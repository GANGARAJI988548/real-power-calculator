# Real Power Calculator

voltage = float(input("Enter voltage (V): "))
current = float(input("Enter current (A): "))
power_factor = float(input("Enter power factor: "))

real_power = voltage * current * power_factor

print(f"Real Power = {real_power:.2f} W")
