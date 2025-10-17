s = input('Введіть рядок: ')
big_letters = []
small_letters = []

for ch in s:
    if ch.isupper():
        big_letters.append(ch)
         
    elif ch.islower():
        small_letters.append(ch)
               
print(f"Великі літери: {''.join(big_letters)}")
print(f"Малі літери: {''.join(small_letters)}")
print(f"Кількість великих літер: {len(big_letters)}")
print(f"Кількість малих літер: {len(small_letters)}")