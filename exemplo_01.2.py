idade = int (input('informe a idade: '))
acompanhante = input('acompanhante? ').upper()

if idade >= 16 or acompanhante == "sim":
  print ('liberado') 
else:
  print ('você não poderá entrar') 
  
