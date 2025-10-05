def show_menu():
    print("options:\n"
          "1)enter number\n"
          "2)show even number\n"
          "3)show odd number\n"
          "4)exit")
    option = int(input("Enter your option:"))
    print("*" * 70)
    return option


number_list = []


def add_number():
    number = int(input("Enter your number:"))
    number_list.append(number)
    return number_list


def even_number():
    for n in number_list:
        if n % 2 == 0:
            print(n)


def odd_number():
    for n in number_list:
        if n % 2 != 0:
            print(n)
