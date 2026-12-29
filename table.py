import os
os.makedirs ("13 YEAR OLD " , exist_ok=True)

for i in range(2,21):
    with open(f"13 YEAR OLD/TABKLE{i}","w") as f :
        f.write(f"MULTIPLICATION TABLE OF {i}\n")
        f.write(f"-------------------------------------------------------------------------\n")

        for j in range (1,11):
            result = i*j
            f.write(f"{j} * {i} = {result}\n")

print("FILES SASVED SUCCESSFULLY !!")
