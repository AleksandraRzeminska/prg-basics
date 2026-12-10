

def text(zdanie):
    słowa = zdanie.split(" ")

    liczba_słów=len(słowa)
    posortowane = sorted(słowa, key=len, reverse=True)
    alfabetycznie= sorted(słowa)

    return liczba_słów, posortowane, alfabetycznie


print(text("An apple a day keeps the doctor away"))





