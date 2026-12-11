###
#Write a program to translate words from English to Polish. 
# The user enters a word in English from the keyboard.
#  The program displays the translation of the 
# word or information that the translation 
# is unavailable.

translations = {
   'computer': 'komputer',
   'mouse': 'myszka',
   'keyboard': 'klawiatura',
   'printer': 'drukarka'
}

słowo = input("Podaj słowo ktróre chcesz przetłumaczyć: ")

if słowo in translations.keys():
    print("Tłumaczenie: ",translations[słowo])
else:
    print("nie ma ")