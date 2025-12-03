f = open(r'C:\Users\sonic\Desktop\Advent of Code\Advent-of-Code\input.txt')
content = f.read()
f.close()
contentsplit = content.split("\n")
num = 50
count = 0

for i in range(len(contentsplit) ):
    if(contentsplit[i][0] == "L"):
        need = num if num != 0 else 100  
        if(int(contentsplit[i][1:])>= need):          
            count = count + ((int(contentsplit[i][1:]) - need)//100) +1
        num = (num - int(contentsplit[i][1:])) % 100

    else:
        need = 100 - num if num != 0 else 100 
        if(int(contentsplit[i][1:])>= need):
            count = count + ((  int(contentsplit[i][1:]) - need ) //100) +1
            #print(count)
        num = (num + int(contentsplit[i][1:])) % 100

print(count)