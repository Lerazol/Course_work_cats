import requests

import json

class TestCats:

    def __init__(self,word):
        self.word = word
        self.url = f"https://cataas.com/cat/says/{self.word}?position=center&font=Impact&fontSize=50&fontColor=%23fff&fontBackground=none"

    def create_file(self):
        response = requests.get(self.url)
        image_data = response.content
        file_rize = response.headers['Content-Length']
        data = {f"Размер файла {self.word}": f'{file_rize} байт'}
        with open(f'{self.word}.json', 'w', encoding="utf-8") as new:
            json.dump(data, new, ensure_ascii=False)
        print("Картинка скачана, файл создан")
        return image_data

class YDbackup:
    base_url = "https://cloud-api.yandex.net/v1/disk/resources"
    doun_url = 'https://cloud-api.yandex.net/v1/disk/resources/upload'

    def __init__(self,token, word):
        self.headers = {"Authorization" : f"OAuth {token}"}
        self.word = word

    def create_folders(self,folder_name):
        params = {"path": folder_name}
        response = requests.put(self.base_url, params=params, headers=self.headers)

        if response.status_code == 201:  # ← Яндекс.Диск возвращает 201 при успешном создании
            print("Папка создана")
            return True
        elif response.status_code == 409:  # ← папка уже существует
            print("Папка уже существует")
            return True
        else:
            print(f"Ошибка создания папки: {response.status_code}")
            return False

    def save_file(self,folder_name,image_data):
        params = {"path": f"{folder_name}/{self.word}.jpg", "overwrite": "true"}
        response = requests.get(self.doun_url, params=params, headers=self.headers)

        # Проверяем статус перед получением href
        if response.status_code != 200:
            print(f" Ошибка: {response.json()}")
            return False

        upload_url = response.json()['href']
        response = requests.put(upload_url, data = image_data)

        if response.status_code == 201:
            print("Картинка загружена на Яндекс.Диск")
        return response.status_code == 201
