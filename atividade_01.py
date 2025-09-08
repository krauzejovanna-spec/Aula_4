preco = float(input('o valor da compra: '))
if preco >= 250:
    desconto = preco * (16 / 100)
    total = preco - desconto
    print (total)
else:
    print (preco)



    

