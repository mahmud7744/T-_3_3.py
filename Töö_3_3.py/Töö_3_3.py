print("*** Arvu uurimine ***")
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0
    
    while b > 0:
        number = b % 10
        summa = summa + number
        if number > suurim:
            suurim = number
        b = b // 10        
    print("Numbrite summa:", summa)
    print("Suurim number:", suurim)  
    if summa % 3 == 0:
        print("Arv jagub 3-ga")
    else:
        print("Arv ei jagu 3-ga")
    print()
    b = arv
    tagurpidi = 0
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10      
    print("Tagurpidi arv:", tagurpidi)   
    if tagurpidi == arv:
        print("Arv on palindroom")
    else:
        print("Arv ei ole palindroom")

