article = input("veuillez saisir un article : ")
quantite = int(input("veuillez saisir la quantite : "))
prix = float(input("saisir le prix en dh : "))
remise = float(input("donner la remise en % : "))

total = quantite * prix
montant_remise = total * remise / 100
a_payer = total - montant_remise

print(f"{quantite} x {article}")
print(f"total : {total:.2f}DH")
print(f"remise : {montant_remise:.2f}DH")
print(f"a_payer : {a_payer:.2f}DH")

