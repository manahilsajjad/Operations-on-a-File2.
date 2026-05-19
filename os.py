new_file = open('Old_File.txt','x')
new_file.close()

import os
print("Checking if file exists or not:")
if os.path.exists("mine_file.txt"):
    os.remove("mine_file.txt")
else:
    print("File does not exist")

mine_file = open("mine_file.txt","w")
mine_file.write("This is a file.")
mine_file.close()

os.remove("new_file2.txt")
os.rmdir('Delete')
