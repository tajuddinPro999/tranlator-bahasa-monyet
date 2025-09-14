import random

def bahasa_nyet(teks):
    hasil = []
    for huruf in teks.lower():
        if huruf == ' ':
            hasil.append(' ')
        else:
            panjang = random.randint(1,2)
            kata_nyet = ''.join(random.choice(["u","a"]) for _ in range(panjang))
            hasil.append(kata_nyet)
    return ''.join(hasil)

print("==== translator bahasa monyet ====")
while True:
    kalimat = input("\nkalimat: ")
    terjemahan = bahasa_nyet(kalimat)

    print(f"terjemahan: {terjemahan}")

