# Зачёт №3, вариант 9 — Онлайн-галерея ArtVortex

## Запуск (терминал PyCharm, папка с manage.py)
    python3 -m pip install django
    python3 manage.py runserver

- http://127.0.0.1:8000/        — страница 1 (коллекции, фильтры, виртуальный тур)
- http://127.0.0.1:8000/artist/ — страница 2 (история художника, примеры работ)

## Где что лежит
- gallery_site/settings.py — настройки (приложение gallery добавлено в INSTALLED_APPS)
- gallery_site/urls.py     — адреса страниц
- gallery/views.py         — функции index и artist (показывают страницы)
- gallery/templates/gallery/index.html, artist.html — HTML-разметка
- gallery/static/gallery/style.css — все стили (CSS)
- gallery/static/gallery/img/ — картинки

## Цвета (3): чёрный #000000, белый #FFFFFF, золотой #F1C40F

## Что отвечать на защите
- header / nav / main / section / footer — теги, из которых собрана страница.
- Меню: ссылки <a> внутри <nav>; в CSS display:flex ставит элементы в ряд.
- Сетка картин: display:grid и grid-template-columns:repeat(3,1fr) — 3 колонки.
- Фильтры: ссылки-кнопки <a href="#impr">, которые переносят к нужному блоку (якоря по id).
- Кнопки: класс .button — золотой фон, при наведении (:hover) цвета меняются местами.
- Картинки: <img src="{% static '...' %}">, object-fit:cover — обрезает под размер блока.
- Футер: контакты, ссылки «Условия доставки/возврата», логотипы спонсоров.
- {% load static %} и {% static %} — подключают CSS и картинки; {% url %} — ссылка на страницу по имени.
- @media (max-width:800px) — стили для телефонов (карточки в одну колонку).
