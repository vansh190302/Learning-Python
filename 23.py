import os

# if(not os.path.exists("data")):
#     os.mkdir("Data")
# for i in range(0,10):
#     os.mkdir(f"Data/Day{i+1}")
print(os.getcwd())
folders = os.listdir("data")
for folder in folders:
    print(folder)