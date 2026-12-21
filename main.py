print("Welcome to REVORA")

device = input("Enter device name: ")
problem = input("Describe the problem: ").lower()

if "charging" in problem:
    diagnosis = "Possible charger or battery issue"
elif "slow" in problem:
    diagnosis = "Possible performance issue"
elif "overheating" in problem:
    diagnosis = "Possible overheating issue - seek professional support"
else:
    diagnosis = "Further diagnosis required"

print("\n--- REVORA Diagnosis Report ---")
print("Device:", device)
print("Problem:", problem)
print("Diagnosis:", diagnosis)
