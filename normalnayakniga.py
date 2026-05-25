 #🟢 УРОВЕНЬ 1 — подключение и проверка

### 🔹 Задание 1. Получить страницу

#1. Отправь GET-запрос на
### 🔹 Задание 2. Заголовок страницы

#1. Получи HTML страницы
#2. Найди тег <title>
#3. Выведи текст заголовка

#🎯 Цель: первое использование BeautifulSoup.

#---

## 🟢 УРОВЕНЬ 2 — поиск элементов

### 🔹 Задание 3. Найти все книги

#1. Найди все карточки книг на главной странице
#2. Посчитай количество книг
#3. Выведи это число

#Подсказка:
#Карточка книги — это article с классом product_pod

#---

### 🔹 Задание 4. Названия книг

#1. Из каждой карточки книги:

 #  * получи название
#2. Выведи все названия списком

#Подсказка:
#Название лежит в теге <h3> → <a>

#---

## 🟡 УРОВЕНЬ 3 — несколько данных

### 🔹 Задание 5. Название + цена

#ля каждой книги получи:

#* название
#* цену

#Вывод должен быть примерно таким:

#A Light in the Attic — £51.77
#Tipping the Velvet — £53.74

#Подсказка:

#* цена в теге <p class="price_color">

#---

### 🔹 Задание 6. Рейтинг книги

#1. Найди рейтинг каждой книги
#2. Выведи:

  # * название
 #  * рейтинг (One, Two, Three…)

#Подсказка:
#Рейтинг — это класс у <p class="star-rating Three">

#---

## 🟠 УРОВЕНЬ 4 — ссылки

### 🔹 Задание 7. Ссылки на книги

#1. Получи ссылку на страницу каждой книги
#2. Преобразуй относительную ссылку в полную
#3. Выведи:

#Название — https://books.toscrape.com/...
   

  # https://books.toscrape.com/
  
  
  
  
  
  
import requests
from bs4 import BeautifulSoup
url = "https://books.toscrape.com/"
response = requests.get(url)
#print(response.status_code)
#print(response.text)

soup = BeautifulSoup(response.text, "html.parser")
#print(soup.title.text)

books=soup.find_all("article", class_="product_pod")
for book in books:
    title=book.h3.a["title"]
    price=book.find("p", class_="price_color").text
    #print(title,price.replace("Â", ""))


book=books[0]
#print(book)

title = book.h3.a["title"]#.text
#print(title)


all_quotes=soup.find_all("div", class_="quote")
for q in all_quotes:
    text=q.find("span", class_="text").text
  #  print( text)
    
    
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL= "https://books.toscrape.com/"

response = requests.get(BASE_URL)
soup=BeautifulSoup(response.text, "html.parser")

books =soup.find_all("article", class_="product_pod")

for book in books:
  title = book.h3.a["title"]
 #print(title)
  
#rating
  rating_tag=book.select_one("p", class_="star-rating")
  #print(rating_tag["class"][1])
  rating=rating_tag=book.select_one("p", class_="star-rating")
  rating =rating_tag["class"][1]
  #link
  link=book.h3.a["href"]
  full_link= BASE_URL + link
  print(full_link)
  print(f"{title} - {rating} - {full_link}")
  
  
  
  