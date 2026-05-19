with open('Hello.txt','w') as file:
    file.write("Hello im Manahil.")
file.close()

with open('Hello.txt','r') as file:
    data = file.readlines()
    print("Words in this file are:")
    for line in data:
        words = line.split()
        print(words)
file.close()
        