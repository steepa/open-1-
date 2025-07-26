import webbrowser
import time

# URL страницы, которую нужно открыть
url = "https://www.youtube.com/shorts/zcRnWw8dYvg"

while True:
# Открываем страницу
    webbrowser.open(url)
    print(f"Страница {url} открыта")
    webbrowser.open(url)
    print(f"Страница {url} открыта")
    webbrowser.open(url)
    print(f"Страница {url} открыта")
    webbrowser.open(url)
    print(f"Страница {url} открыта")
    webbrowser.open(url)
    print(f"Страница {url} открыта")
    webbrowser.open(url)
    print(f"Страница {url} открыта")
    webbrowser.open(url)
    print(f"Страница {url} открыта")
    webbrowser.open(url)
    print(f"Страница {url} открыта")
    webbrowser.open(url)
    print(f"Страница {url} открыта")
    webbrowser.open(url)
    print(f"Страница {url} открыта")
    webbrowser.open(url)
    print(f"Страница {url} открыта")
    webbrowser.open(url)
    print(f"Страница {url} открыта")
# Ждем 5 секунд
    time.sleep(60)

# Закрываем страницу (этот метод работает не во всех браузерах)
# В некоторых случаях может потребоваться закрыть браузер вручную
    webbrowser.open_new(url)  # Попытка закрыть через открытие новой вкладки (не всегда работает)
    print(f"Попытка закрыть страницу {url}")