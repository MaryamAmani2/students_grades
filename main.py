
from my_modul import *

while True:
    choice = show_menu()
    if choice == 1:
        a = add_name()
        print("*" * 70)
    elif choice == 2:
        b = add_number()
        print("*" * 70)
    elif choice == 3:
        c = show_average()
        print("average_number:", c)
        print("*" * 30)
    elif choice == 4:
        d = show_list()
        print("*" * 30)
    elif choice == 5:
        e = remove_name()
        print("*" * 30)
    elif choice == 6:
        f = remove_number()
        print("*" * 30)
    elif choice == 7:
        print("bye")
        break
    else:
        print("invalid option")
