cyc1 = int(input("Enter Cyclist 1's speed."))
cyc2 = int(input("Enter Cyclist 2's speed."))
cyc3 = int(input("Enter Cyclist 3's speed."))
avg = (cyc1+cyc2+cyc3)//3
print(f"The average cycle speed is {avg}.")
if cyc1<avg:
    print("Cyclist 1 needs to hurry up.")
if cyc2<avg:
    print("Cyclist 2 needs to hurry up.")
if cyc3<avg:
    print("Cyclist 3 needs to hurry up.")