while True:
    try:
        N = int(input("Nhap so nguyen duong N: "))

        if N > 0:
            break
        else:
            print("N phai la so nguyen duong! Vui long nhap lai.")

    except ValueError:
        print("Du lieu khong hop le! Vui long nhap lai.")

# Tinh tong tu 1 den N
tong = 0

for i in range(1, N + 1):
    tong += i

# In ket qua
print("Tong tu 1 den", N, "la:", tong)

# Kiem tra chan le
if tong % 2 == 0:
    print("Tong la so chan")
else:
    print("Tong la so le")
