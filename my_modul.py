def show_menu():
    print("options:\n"
          "1)add name\n"
          "2)add number\n"
          "3)show average\n"
          "4)show list\n"
          "5)remove name\n"
          "6)remove number\n"
          "7)exit")
    option = int(input("Enter your option:"))
    print("*" * 30)
    return option


number_list = []
name_list = []


def add_name():
    name = input("Enter your name:")
    name_list.append(name)
    return name_list


def add_number():
    number = float(input("Enter your number:"))
    number_list.append(number)
    return number_list


def show_average():
    average = sum(number_list) / len(number_list)
    return average


def show_list():
    print("number_list:", number_list)
    print("name_list:", name_list)


def remove_name():
    remove_n = input("Enter your name you want to delete:")
    name_list.remove(remove_n)
    return name_list


def remove_number():
    remove_num = float(input("Enter your number you want to delete:"))
    number_list.remove(remove_num)
    return number_list
