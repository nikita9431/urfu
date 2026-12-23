Практическое задание: настройка SSH-доступа к GitHub



Выполнил: Новский Никита Владимирович



 1. Установка SSH-клиента и генерация ключевой пары



Проверена версия SSH-клиента в Windows PowerShell:



```powershell

ssh -V

\# OpenSSH\_for\_Windows\_9.5p2, LibreSSL 3.8.2

Сгенерирована пара ключей ed25519 с парольной фразой:



ssh-keygen -t ed25519 -C "kingofsexandmagic@gmail.com"


Приватный ключ сохранён в C:\Users\minse\.ssh\id_ed25519, публичный — в C:\Users\minse\.ssh\id_ed25519.pub.

2. Добавление публичного ключа в аккаунт GitHub
Публичный ключ добавлен в настройках GitHub: Settings → SSH and GPG keys → New SSH key.

Скриншот в папке ДЗ

3. Проверка SSH-подключения к GitHub
Выполнена команда:

powershell
ssh -T git@github.com
Результат:

text
Hi nikita9431! You've successfully authenticated, but GitHub does not provide shell access.
Скриншот в папке ДЗ

4. Работа с репозиторием по SSH
Репозиторий клонирован по SSH-URL:

git clone git@github.com:nikita9431/urfu.git
Внесены изменения, выполнен коммит и пуш:

powershell
git add .
git commit -m "Add SSH setup documentation and screenshots"
git push
Операция git push прошла без ввода пароля от аккаунта GitHub — аутентификация выполнена по SSH-ключу.

Ссылка на репозиторий
https://github.com/nikita9431/urfu

