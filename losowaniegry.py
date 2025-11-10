import random
from tkinter import *

root = Tk()
root.title("losowanie gry")
root.geometry("650x350")
root.resizable(False, False)

fgkolor = "NavajoWhite3"
bgkolor = "gray15"
kolorokejki = "gray25"
bgkoloraktywny = "gray18"
czcionka = "Chlakh"


kolor = ""

root.config(bg=bgkolor)

e = Label(root,bg=bgkolor,width=650,font =(czcionka,35))
e.grid(row=0,column=0,columnspan=2,sticky="NEWS")

def losowaniekoloru():
    kolory = ["cornsilk2","bisque4","bisque3","NavajoWhite3","NavajoWhite2"]
    kolor = kolory[random.randint(0,len(kolory) - 1)]
    e.config(fg=kolor)

def wylosowaniegry():
    minecrafty = ["minecraft", "minecraft dungeons"]
    fps = ["battlefield V", "battlefield 1", "call of duty WW2", "call of duty mw 2 remastered",
           "borderlands 3", "call of duty black ops 4"]
    nfs = ["NFS Payback", "NFS Heat", "NFS hot pursuit"]
    resztagier = ["Overcooked 2", "Terraria", "Goat simulator", "Uno", "Rocket League",
                  "adVenture Capitalist", "Wiedźmin 3", "Horizon zero dawn", "Subnautica", "Sonic"]
    gryna2osoby = ["minecraft","minecraft dungeons",'call of duty WW2',"borderlands 3","Overcooked 2","Terraria","Goat simulator",
                   "Uno","Rocket League"]
    foldery = [minecrafty, fps, nfs,resztagier, gryna2osoby]
    foldery2 = foldery
    global czylista
    x = 0
    for i in czylista:
        print(i.get())
        if i.get() == 0:
            foldery2.remove(foldery2[x])
        else:
            x += 1
    if foldery2 == []:
        e.config(text="wybierz foldery!")
        losowaniekoloru()
    else:
        wylosowanegry = []
        for i in foldery2:
            for j in i:
                wylosowanegry.append(j)
        print(wylosowanegry)
        gra = wylosowanegry[random.randint(0,len(wylosowanegry) - 1)]
        print(gra)
        e.config(text=gra)
        losowaniekoloru()


Grid.rowconfigure(root, 0, weight=1)
Grid.columnconfigure(root, 0, weight=1)
Grid.rowconfigure(root, 1, weight=1)
Grid.columnconfigure(root, 1, weight=1)

ramka = LabelFrame(root,font =(czcionka,24),text = "wybierz foldery",bg=bgkolor,fg=fgkolor)
ramka.grid(row=1,padx=15,sticky="W")

czyminecraftyvar = IntVar(value=1)
czyminecrafty = Checkbutton(ramka,font =(czcionka,20),bg = bgkolor,fg=fgkolor,selectcolor=kolorokejki,activebackground=bgkolor,activeforeground=fgkolor,text="minecrafty",variable=czyminecraftyvar)

czyfpsyvar = IntVar(value=1)
czyfpsy = Checkbutton(ramka,font =(czcionka,20),bg = bgkolor,fg=fgkolor,selectcolor=kolorokejki,activebackground=bgkolor,activeforeground=fgkolor,text="fpsy",variable=czyfpsyvar)

czyresztagiervar = IntVar(value=1)
czyresztagier = Checkbutton(ramka,font =(czcionka,20),bg = bgkolor,fg=fgkolor,selectcolor=kolorokejki,activebackground=bgkolor,activeforeground=fgkolor,text="reszta gier",variable=czyresztagiervar)

czynfsyvar = IntVar(value=1)
czynfsy = Checkbutton(ramka,font =(czcionka,20),bg = bgkolor,fg=fgkolor,selectcolor=kolorokejki,activebackground=bgkolor,activeforeground=fgkolor,text="nfsy",variable=czynfsyvar)

czygryna2osobyvar = IntVar(value=1)
czygryna2osoby = Checkbutton(ramka,font =(czcionka,20),bg = bgkolor,fg=fgkolor,selectcolor=kolorokejki,activebackground=bgkolor,activeforeground=fgkolor,text="gry na 2 osoby",variable=czygryna2osobyvar)

czylista = [czyminecraftyvar,czyfpsyvar,czynfsyvar,czyresztagiervar,czygryna2osobyvar]

przycisk = Button(root,bd=0,text="losuj gre",padx=5,pady=5,bg="gray16",fg=fgkolor,activebackground=bgkoloraktywny,activeforeground=fgkolor,font =(czcionka,40),command=wylosowaniegry)

czyminecrafty.grid(row=2,column=0,sticky="W")
czyfpsy.grid(row=3,sticky="W")
czynfsy.grid(row=4,sticky="W")
czyresztagier.grid(row=5,sticky="W")
czygryna2osoby.grid(row=6,sticky="W")

przycisk.grid(row=1,column=1,sticky="W")
root.mainloop()
