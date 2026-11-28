#LET'S MAKE A CALCULATOR

#sebagai pembuka dan perintah
kalkulator_butut = input("enter an operator (+, -, *, /, **): ")    


#sistem dalemnya

#looping biar bisa diulang menggunakan while True function
while True:
    # kalau operator gak valid, langsung kasih peringatan dan lompat ulang
    if kalkulator_butut not in ["+", "-", "*", "/", "**"]:
        print("et dh masukkin yg bener nape tong tong 😤")
        kalkulator_butut = input("enter an operator (+, -, *, /, **): ")
        continue

    # kalau operator gak valid, langsung kasih peringatan dan lompat ulang
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if kalkulator_butut == "+":
        print(f"the result is {float(num1 + num2)}")
    elif kalkulator_butut == "-": 
        print(f"the result is {float(num1 - num2)}")
    elif kalkulator_butut == "*":
        print(f"the result is {float(num1 * num2)}")
    elif kalkulator_butut == "/":
        print(f"the result is {float(num1 / num2)}")
    elif kalkulator_butut == "**":
        print(f"the result is {float(num1 ** num2)}")
    
    #restart the program
    restart = input("Do you want to restart the calculator? (yes/no): ")
    if restart == "yes":
        print("Oke gas oke gas lanjut")
        kalkulator_butut = input("enter an operator (+, -, *, /, **): ")   
        if kalkulator_butut not in ["+", "-", "*", "/", "**"]:
            print("et dh masukkin yg bener nape tong tong")
            kalkulator_butut = input("enter an operator (+, -, *, /, **): ")
            continue
    else:
        print("okedeh makasih udah make kalkulator butut ini🙌😘")
        break

    # ⚠️ PENTING: Perhatikan urutan eksekusi baris demi baris
# Python menjalankan kode dari atas ke bawah, kiri ke kanan
# Jadi urutan penulisan sangat menentukan hasil akhir
# Contoh: jika input angka ditulis sebelum validasi operator,
# maka program tetap meminta angka meski operator salah
