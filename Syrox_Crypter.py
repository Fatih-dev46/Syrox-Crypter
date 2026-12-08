import os
import sys
KEY = "k9!P#m4@R*x7$W^z2&L(n5)Q_v8%T+y1!B~c6-H=j3?D/g0;F:s9#M$a4^K&p2!Zu7@Y*e3$N^q8&V(w5)X_r1%J+t4!C~z9-G=h6?S/d2;B:f0#L$k8^P&o3*M(i7)An2_W%b9+E!v4~F-x8=Q?y5/H;c1:R#g6$T^p0&K(z3)J_m7%D+l2!S~w9-A=o4?Ze6/U;d1:G#t8$B^r3&Y(q7)P_s0%C+k5!M~n2-V=f9?L/h4;W:j8#X$z1^N&a6*Q"
KEY_BYTE = KEY.encode("utf-8")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
def encrypt_file(file_name: str) -> None:
  if file_name in ("Syrox_Crypter.py", "Syrox_Crypter.exe", "Syrox_Crypter.bin", "Syrox Crypter", "Syrox_Crypter"):
    return

  if file_name.endswith(".enc"):
    return

  with open(file_name, "rb") as f:
    data = f.read()

  encrypted_data = bytes(
      byte ^ KEY_BYTE[i % len(KEY_BYTE)] for i, byte in enumerate(data)
  )
  output_name = f"{file_name}.enc"

  with open(output_name, "wb") as f:
    f.write(encrypted_data)
  os.remove(file_name)


def decrypt_file(file_name: str) -> None:
  if not file_name.endswith(".enc"):
    return

  output_name = file_name[:-4]

  with open(file_name, "rb") as f:
    data = f.read()

  decrypted_data = bytes(
      byte ^ KEY_BYTE[i % len(KEY_BYTE)] for i, byte in enumerate(data)
  )

  with open(output_name, "wb") as f:
    f.write(decrypted_data)
  os.remove(file_name)


print(r'''
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣤⣤⣤⣄⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀  ad8888888888ba
⠀⠀⠀⠀⠀⠀⠀⣰⣿⣿⣿⠟⠉⠀⠀⠀⠈⠙⠿⣿⣿⣷⡄⠀⠀⠀⠀⠀⠀⠀ dP'         `"8b,
⠀⠀⠀⠀⠀⠀⢰⣿⣿⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠙⣿⣿⣿⡀⠀⠀⠀⠀⠀⠀ 8  ,aaa,       "Y888a     ,aaaa,     ,aaa,  ,aa,
⠀⠀⠀⠀⠀⠀⣸⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣿⣿⡇⠀⠀⠀⠀⠀⠀ 8  8' `8           "8baaaad""""baaaad""""baad""8b
⠀⠀⠀⠀⠀⠀⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⡇⠀⠀⠀⠀⠀⠀ 8  8   8              """"      """"      ""    8b
⠀⠀⠀⠀⠀⠀⢿⣿⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣿⣿⡇⠀⠀⠀⠀⠀⠀ 8  8, ,8         ,aaaaaaaaaaaaaaaaaaaaaaaaddddd88P
⠀⠀⠀⠀⢠⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⣤⡀⠀⠀⠀⠀ 8  `"""'       ,d8""
⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⡿⠋⠉⠉⠛⣿⣿⣿⣿⣿⣿⣿⣿⣷⠀⠀⠀⠀ Yb,         ,ad8"  
⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⣸⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀  "Y8888888888P"
⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⡶⠀⠀⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀
⠀⠀⠀⠀⢻⣿⣿⣿⣿⣿⣿⣿⣿⠃⠀⠀⠸⣿⣿⣿⣿⣿⣿⣿⣿⠏⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠙⢿⣿⣿⣿⣿⣿⡏⠀⠀⠀⠀⢻⣿⣿⣿⣿⣿⡿⠃⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠈⠛⢿⣿⣿⣶⣶⣶⣶⣶⣾⣿⣿⠿⠛⠁⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠙⠛⠛⠉⠉⠉⠀
''')

print("""
1)Encrypt a file
2)Decrypt a file
3)Encrypt eveything in path
4)Decrypt everything in path
5)Exit""")

while True:
  try:
    user_choice = int(input("Enter number: "))

    if user_choice == 1:
      try:
        file_name = input("Enter file name with extention: ")
        encrypt_file(file_name)
        
      except FileNotFoundError as e:
        print(e)

    elif user_choice == 2:
      try:
        file_name = input("Enter file name with extention: ")
        decrypt_file(file_name)

      except FileNotFoundError as e:
        print(e)

    elif user_choice == 3:
      for files in os.listdir("."):
        if os.path.isfile(files) and not files.endswith(".enc"):
          encrypt_file(files)
      print("Files are encrypted.")

    elif user_choice == 4:
      for files in os.listdir("."):
        if os.path.isfile(files) and files.endswith(".enc"):
          decrypt_file(files)
      print("Files are decrypted.")

    elif user_choice == 5:
      break

    else:
      print("Invalid option!\nTry (1,2,3,4,5)")

  except ValueError as e:
    print("Print you cant type string!")
