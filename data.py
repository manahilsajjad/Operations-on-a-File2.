with open('Hello.txt') as fp:
    data1 = fp.read()

with open('Bye.txt') as fp:
    data2 = fp.read()
data1 += "\n"
data1 += data2
print("Mergin two files..")
with open('Merged.txt','w') as fp:
    fp.write(data1)