module = "Programmation Python"
note_cc = 12.5
note_projet = 15
note_examen = 9.5

moyenne = note_cc * 0.2 + note_projet * 0.2 + note_examen * 0.6

print("Module :", module)
print("Moyenne :", round(moyenne, 2))

if moyenne >= 10:
    print("Module validé")
else:
    print("Module non validé")
