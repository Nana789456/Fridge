# Сервис по хранению продуктов

## Функционал сервиса:


## Архитектура:


## Проектная реализация:


## Запуск проекта (универсальная часть)


## Запуск проекта на удалённом сервере


## Отправка на GitHub существующего проекта (инициализация)
- Создать одноимённый проект в GitHub
- В терминале проекта на локальной машине последовательно выполнить:
```bash
git config --global user.name "Имя на GitHub"
git config --global user.email "your.email@example.com"
git remote add origin https://github.com/Nana789456/Fridge.git
# ИЛИ если origin уже существует и нужно изменить URL:
# git remote set-url origin https://github.com/Nana789456/Fridge.git
git branch -M main
git push -u origin main
```
- Далее нужно ввести token авторизации, который нужно создать в GitHub
