def pangkat():
  a = int(input("Masukan bilangan : "))
  b = int(input("Masukan pangkat : "))

  hasil = 1
  for i in range (b):
      hasil *= a

  print(f"Hasil {a} pangkat {b} adalah {hasil}")

def deret(n):
  a, b = 1, 2
  c, d = 3, 5

  hasil = 0
  tanda = 1

  for i in range(n):
      hasil += tanda * (a / b)

      a, b = b, a + b
      tanda *= -1

  print("Hasil deret : ", hasil)

while True:
    print("\nNIM Ganjil")
    print("1. A pangkat B")
    print("2. Hitung deret")
    print("0. Keluar")

  pilih = input("Masukan pilihan : ")

if pilih == "1":
    pangkat()
elif pilih == "2":
    n = int(input("Masukan jumlah N : "))
    deret(n)
elif pilih == "0":
    print("Program telah selesai")
else:
    print("Pilihan tidak valid")
