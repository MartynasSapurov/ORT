class Duomenys(object):
    def __init__(self, miestas, apskritis, gyventoju_sk):
        self.miestas = miestas
        self.apskritis = apskritis
        self.gyventoju_sk = gyventoju_sk
    
    def spausdinimas(self):
        print(self.miestas, self.apskritis, self.gyventoju_sk)


with open("U2.txt") as file:
    k = int(file.readline())
    duomenys = []
    for _ in range(k):
        failo_eilute = file.readline()
        duomenys.append(Duomenys(failo_eilute[:20], failo_eilute[20:33], int(failo_eilute[33:])))
    
apskritys = list({item.apskritis for item in duomenys})
apskritys = [[item, 0, 0] for item in apskritys]

for i in range(len(apskritys)):
    for item in duomenys:
        if apskritys[i][0] == item.apskritis:
            apskritys[i][2]+=item.gyventoju_sk
            if apskritys[i][1] == 0:
                apskritys[i][1] = item.gyventoju_sk
            elif apskritys[i][1] > item.gyventoju_sk:
                apskritys[i][1] = item.gyventoju_sk

maziausi_miestai = [item[1] for item in apskritys]
maziausi_miestai.sort(reverse=False)
print(maziausi_miestai)

rezultatas = []

for item in maziausi_miestai:
    for item2 in apskritys:
        if item == item2[1]:
            rezultatas.append(item2)

with open("Rez2.txt", "w") as file:
    file.writelines(f"{len(rezultatas)}")
    for item in rezultatas:
        file.writelines(f"{item}")






