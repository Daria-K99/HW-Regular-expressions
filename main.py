from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)
pprint(contacts_list)

# TODO 1: выполните пункты 1-3 ДЗ
# 1: приводим в порядок ФИО
header = contacts_list[0]
contacts = contacts_list[1:]
new_contacts = []

for contact in contacts:

    fio = " ".join(contact[:3]).split()

    lastname = ""
    firstname = ""
    surname = ""

    if len(fio) > 0:
        lastname = fio[0]

    if len(fio) > 1:
        firstname = fio[1]

    if len(fio) > 2:
        surname = fio[2]

    contact[:3] = [lastname, firstname, surname]


# 2: приводим в порядок номера телефонов

    phone_pattern = re.compile(
        r"(\+7|8)\s*\(?(\d{3})\)?[-\s]*(\d{3})[-\s]*(\d{2})[-\s]*(\d{2})\s*(?:\(?(?:доб.)\s*(\d{4})\)?)?"
    )

    phone_replacement = r"+7(\2)\3-\4-\5"

    if re.search(phone_pattern, contact[5]):
        contact[5] = re.sub(phone_pattern, phone_replacement, contact[5])

        # если есть добавочный номер
        ext = re.search(phone_pattern, contact[5])

    # отдельно добавляем доб.
    match = re.search(phone_pattern, contact[5])

    if match and match.group(6):
        contact[5] = re.sub(
            phone_pattern,
            r"+7(\2)\3-\4-\5 доб.\6",
            contact[5]
        )

    new_contacts.append(contact)

# 3: объединяем дубли

contacts_dict = {}

for contact in new_contacts:
    key = (contact[0], contact[1])  # Фамилия + Имя

    if key not in contacts_dict:
        contacts_dict[key] = contact
    else:
        existing_contact = contacts_dict[key]

        for i in range(len(contact)):
            if existing_contact[i] == "":
                existing_contact[i] = contact[i]

# итоговый список
final_contacts = [header] + list(contacts_dict.values())

pprint(final_contacts)


# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  # Вместо contacts_list подставьте свой список
  datawriter.writerows(final_contacts)