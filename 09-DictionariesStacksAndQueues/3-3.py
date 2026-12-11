

expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}" # brackets ok
expression2 = "[(2+3]/4)"                 # brackets not correct
expression3 = "(2-3*4+(5/6)"              # brackets not correct

def f(expression):
   stack = []
   # Słownik parujący nawiasy zamykające z otwierającymi
   pairs = {')': '(', ']': '[', '}': '{'}

   for char in expression:
      # 1. Jeśli znak jest nawiasem otwierającym -> odłóż na stos
      if char in '([{':
         stack.append(char)
      
      # 2. Jeśli znak jest nawiasem zamykającym -> sprawdź zgodność
      elif char in ')]}':
         # Jeśli stos jest pusty, nie ma czego zamknąć -> błąd
         if not stack:
            return False
         
         # Zdejmij ostatni nawias otwierający i porównaj z zamykającym
         last_open = stack.pop()
         if last_open != pairs[char]:
            return False

   # 3. Na koniec stos musi być pusty (wszystkie otwarte nawiasy zostały zamknięte)
   return not stack


print(f("[(2+3)*4+5]/6-{(7*8)+[4]}")) # brackets ok
print(f("[(2+3]/4)"))                 # brackets not correct
print(f("(2-3*4+(5/6)"))  
