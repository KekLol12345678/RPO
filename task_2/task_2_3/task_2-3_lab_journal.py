researcher_full_name = input("Введите ФИО исследователя: ")
experiment_date = input("Введите дату: ")
experiment_name = input("Введите название эксперимента: ")
experiment_conclusion = input("Введите вывод: ")

with open("journal.txt", "w", encoding="utf-8") as file:
    file.write("+--------------------------------------------------+\n")
    file.write("| Электронный лабораторный журнал                  |\n")
    file.write("+--------------------------------------------------+\n")
    file.write(f"| ФИО исследователя : {researcher_full_name:<28} |\n")
    file.write(f"| Дата             : {experiment_date:<28} |\n")
    file.write(f"| Эксперимент      : {experiment_name:<28} |\n")
    file.write("+--------------------------------------------------+\n")
    file.write("| Вывод:                                           |\n")
    file.write(f"| {experiment_conclusion:<48} |\n")
    file.write("+--------------------------------------------------+\n")

print("Файл 'journal.txt' успешно сформирован!")
