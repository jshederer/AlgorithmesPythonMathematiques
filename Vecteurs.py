#Détermine si des vecteurs sont colinéaires, orthogonaux ou ni colinéaires ou orthogonaux
x1 = float(input("Rentrer l'abscisse du vecteur 1:"))
y1 = float(input("Rentrer l'ordonnée du vecteur 1:"))
x2 = float(input("Rentrer l'abscisse du vecteur 2:"))
y2 = float(input("Rentrer l'ordonnée du vecteur 2:"))

print('Vecteur 1: (%s,%s)'%(x1,y1))
print('Vecteur 2: (%s,%s)'%(x2,y2))
colineaires = False
orthogonaux = True

if x1*y2 - x2*y1 == 0:
    print('Les vecteurs sont colinéaires')
    colineaires = True
    
if x1*x2+y1*y2 == 0:
    print('Les vecteurs sont orthogonaux')
    orthogonaux = True
    
if not colineaires and not orthogonaux:
    print('Les vecteurs ne sont ni colinéaires ni orthogonaux')
