numero = int(input("Syötä jokin luku: "))
onAlkuluku = True
for n in range(2,numero):
    if numero % n == 0:
        onAlkuluku = False
        break

if onAlkuluku:
    print("Numero ", numero, " on alkuluku.")
else:
    print("Numero ", numero, " ei ole alkuluku.")
