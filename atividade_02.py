compra = int (input('o valor da compra: '))
forma_de_pagamento = input('forma de pagamento').upper()

if compra >= 250 and forma_de_pagamento == "A VISTA":
    desconto = compra * (16 /100)
    total = compra - desconto
    print(total)
else:
    print(compra)
