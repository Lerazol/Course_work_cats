from OOP_Cats import TestCats, YDbackup


def run():
    word = input("Введите слово для поиска кота(англ): ")
    token = input("Введите ваш токен Яндекс.Диска: ")

    a = TestCats(word)
    image_data = a.create_file()

    backup = YDbackup(token,word)  # ← token импортирован из settings
    backup.create_folders("PD-134")

    backup.save_file("PD-134",image_data)



run()
