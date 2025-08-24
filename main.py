import time
import random
import zdania

def levenshtein(s1, s2):
    if len(s1) < len(s2):
        return levenshtein(s2, s1)
    if len(s2) == 0:
        return len(s1)
    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
    return previous_row[-1]

def main():
    print("Witaj w programie generującym losowe zdania i testyjącym czas twojego pisania.")
    print("Naciśnij Enter, aby rozpocząć...")
    input()
    
    zdanie = random.choice(zdania.zdania)
    print(f"Napisz to zdanie jak najszybciej: \n{zdanie}")
    user_input = input("nacinij Enter zeby zacząć: ")
    czas = time.time()
    user_input = input()
    czas = time.time() - czas
    print(f"Czas: {czas:.2f} sekund")
    odleglosc = levenshtein(zdanie, user_input)
    procent = (1 - odleglosc / max(len(zdanie), len(user_input))) * 100
    print(f"Dokładność: {procent:.2f}%")
    rpm = len(user_input) / (czas / 60) / 5
    print(f"Twoje RPM (szybkość pisania): {rpm:.2f}")
    jescze = input("Chcesz spróbować jeszcze raz? (t/n): ")
    if jescze.lower() == 't':
        main()

if __name__ == "__main__":
    main()