def somma(a, b):
    return a + b

def sottrazione(a, b):
    return a - b

def moltiplicazione(a, b):
    return a * b

def divisione(a, b):
    if b == 0:
        return "Errore: divisione per zero"
    return a / b

print(somma(10, 5))
print(sottrazione(10, 5))
print(moltiplicazione(10, 5))
print(divisione(10, 5))

def potenza(a, b):
    risultato = a ** b
    print("Il risultato e: " + risultato)
    return risultato