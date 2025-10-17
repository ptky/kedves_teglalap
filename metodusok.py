import os
def egyenlet():
    print("Az egyenlet: a*x+b=0")
    a = int(input("Add meg az a értékét: "))
    b = int(input("Add meg a b értékét: "))
    if a != 0:
        szamitas = -b/(a)
        print(f"Az x eredménye: {szamitas}")
    elif b == 0 and a == 0:
        print("mind a ketto szamod 0 tehat a megoldas 0")
    
    else:
        print("Nem lehet 0-val osztani!")

def teglalap():
    os.system('cls' if os.name == 'nt' else 'clear')
    a = int(input("Add meg az a oldalt: "))
    b = int(input("Add meg a b oldalt: "))
    kerulet = 2*a+2*b
    terulet = a*b
    kisteglalap = False
    negyzet = False
    keskenyteglalap = False
    szoveg = ""
    if kerulet < 100 and terulet < 100:
        kisteglalap = True
        szoveg+="Ez egy kis téglalap. "
    if a == b:
        negyzet = True
        szoveg+="Ez egy négyzet. "
    if a*3 < b or b*3 < a: 
        keskenyteglalap = True
        szoveg+="Ez egy keskeny téglalap. "
    print(szoveg)
        

teglalap()