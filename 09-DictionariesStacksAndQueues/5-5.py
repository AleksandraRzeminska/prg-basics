###
#Write a program that 
# counts how many times each word appears in a paragraph.


paragraph = "cat dog mouse cat rat cat mouse"

słowa=paragraph.split()

słowa_liczebność={}

for slowo in słowa:
    if slowo in słowa_liczebność:
        słowa_liczebność[slowo]+=1
    else:
        słowa_liczebność[slowo]=1

for key, value in słowa_liczebność.items():
    print(f"{key} : {value}")
