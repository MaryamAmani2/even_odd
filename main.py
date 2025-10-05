from module import *

while True:
    choice = show_menu()
    if choice == 1:
        a = add_number()
        print("*" * 70)
    elif choice == 2:
        b = even_number()
        print("*" * 70)
    elif choice == 3:
        c = odd_number()
        print("*" * 70)
    elif choice == 4:
        print("bye")
        break
    else:
        print("invalid option")
