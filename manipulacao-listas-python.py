lista = [2,5,8,10,12,15,18,20,23,25,28]
impar = list( filter(lambda x: x % 2 == 1,lista))
print(impar)
quadrado = list(map(lambda c: c**2,impar))
print(quadrado)
print(list(quadrado))