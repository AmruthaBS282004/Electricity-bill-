"""
Smart IoT Energy Meter - Static Dataset Example (Fixed for Windows Encoding)
"""

import csv
import matplotlib.pyplot as plt

# ---------------- Sample Dataset ----------------
current_readings = [0.5, 1.2, 2.0, 1.8, 3.5, 2.2, 0.9, 4.0, 1.5, 2.8]

# ---------------- Configurations ----------------
CSV_FILE = "static_energy_usage.csv"
ELECTRICITY_RATE = 8.5   # INR per kWh
VOLTAGE = 230            # Indian grid voltage

# ---------------- Initialize ----------------
total_energy = 0  # kWh
results = []

# ---------------- Process Data ----------------
for i, current in enumerate(current_readings):
    power = current * VOLTAGE                    # Power in Watts
    energy = (power * 1) / 3600000               # Energy in kWh (1 second interval)
    total_energy += energy
    cost = total_energy * ELECTRICITY_RATE

    timestamp = f"T{i+1}"
    results.append([timestamp, current, power, total_energy, cost])

    print(f"{timestamp}: Current={current:.2f} A | Power={power:.2f} W | "
          f"Energy={total_energy:.4f} kWh | Cost=INR {cost:.2f}")

# ---------------- Save to CSV ----------------
with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Time", "Current(A)", "Power(W)", "Energy(kWh)", "Cost(INR)"])
    writer.writerows(results)

print(f"\n✅ Data saved to {CSV_FILE}")

# ---------------- Plot Graph ----------------
time_labels = [row[0] for row in results]
power_values = [row[2] for row in results]

plt.figure(figsize=(8, 4))
plt.plot(time_labels, power_values, marker="o", color="b", linestyle="-")
plt.title("Power Consumption Over Time")
plt.xlabel("Time Interval")
plt.ylabel("Power (Watts)")
plt.grid(True)
plt.show()
