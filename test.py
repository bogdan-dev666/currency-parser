import requests

url = "https://cbr-xml-daily.ru/daily_json.js"
response = requests.get(url)  # Отправляем запрос на сервер ЦБ
data = response.json()  # Превращаем ответ в обычный словарь Python

usd = data["Valute"]["USD"]["Value"]
eur = data["Valute"]["EUR"]["Value"]
cny = data["Valute"]["CNY"]["Value"]

print(f"Курс ЦБ РФ на сегодня:")
print(f"Доллар (USD): {usd} ₽")
print(f"Евро (EUR): {eur} ₽")
print(f"Юань (CNY): {cny} ₽")