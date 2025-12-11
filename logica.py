idade = int(input("Qual sua idade? "))
ingresso = int(input("Tem ingresso? (1.sim / 2.não) "))
vip = int(input("Tem VIP? (1.sim / 2.não) "))

if idade >= 18:
    print ("acesso liberado")
    
elif vip == 1 or ingresso == 1:
    print("Acesso negado, voce e menor de idade.")
    
else:
    print("Acesso negado")