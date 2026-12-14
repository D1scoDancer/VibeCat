<p align="center">
  <img src="concepts/kitten-v2.png" width="196" alt="VibeCat в белых наушниках с розовым бантом">
</p>
<h1 align="center">VibeCat для Codex CLI</h1>

[English](README.md)

Рыжий котёнок в белых наушниках печатает лапками и проверяет результат с лупой. В перерывах он моргает и слегка шевелит хвостом.

**[Скачать VibeCat-codex.zip](https://github.com/D1scoDancer/VibeCat/releases/latest/download/VibeCat-codex.zip)** · [Все версии](https://github.com/D1scoDancer/VibeCat/releases)

## Установка

1. Скачайте и распакуйте `VibeCat-codex.zip`. Внутри находится папка `vibecat` с файлами `pet.json` и `spritesheet.webp`.
2. Перенесите папку `vibecat` целиком в `~/.codex/pets/`. Если задана переменная `CODEX_HOME`, используйте `$CODEX_HOME/pets/`.
3. Откройте Codex CLI и введите `/pets vibecat` строчными буквами. Можно также открыть список командой `/pets` и выбрать **VibeCat**. Команда `/pets off` отключает питомца.

На macOS и Linux для второго шага можно выполнить эти команды из каталога, где лежит папка `vibecat`, или из корня клонированного репозитория.

```sh
dest="${CODEX_HOME:-$HOME/.codex}/pets/vibecat"
mkdir -p "$dest"
cp -i vibecat/pet.json vibecat/spritesheet.webp "$dest/"
```

## Обновление

1. Скачайте и распакуйте [последний релиз](https://github.com/D1scoDancer/VibeCat/releases/latest/download/VibeCat-codex.zip) или выполните `git pull --ff-only` в клоне на ветке `main`.
2. Повторите копирование из раздела «Установка». Подтвердите замену **обоих** файлов. В `pet.json` записан порядок кадров, а в `spritesheet.webp` — сами кадры.
3. В открытом сеансе Codex CLI снова введите `/pets vibecat`, чтобы загрузить новую версию. Команда выбирает локальную копию. На каждом компьютере файлы нужно обновить отдельно.

## Анимации

Когда Codex работает, котёнок печатает лапками. В ожидании ответа он наклоняет голову и поднимает лапку. Когда работа завершена, котёнок достаёт лупу, а при ошибке опускает голову и закрывает глаза. В перерывах он моргает и шевелит хвостом.

В превью также есть бег влево и вправо, приветствие и прыжок. Эти четыре анимации доступны в клиентах, которые их поддерживают.

![Девять анимаций VibeCat](vibecat-preview.gif)

## Если котёнок не появляется

- При ошибке `Failed to load pet: load ambient pet` проверьте регистр. В команде `/pets vibecat` используется точное имя папки `vibecat`. В меню котёнок отображается как **VibeCat**.
- Проверьте путь к манифесту. По умолчанию это `~/.codex/pets/vibecat/pet.json`. Рядом с ним должен лежать `spritesheet.webp`.
- Используйте iTerm2 версии 3.6 или новее либо терминал с поддержкой Kitty Graphics или Sixel. Запустите Codex вне tmux и Zellij. Подробнее в [документации о питомцах Codex CLI](https://learn.chatgpt.com/docs/pets).

## Сборка из исходников

В основе VibeCat лежит [второй вариант персонажа](concepts/kitten-v2.png). В [artwork](artwork) сохранены исходные позы и запросы для ImageGen. Скрипт [build.py](build.py) собирает 57 кадров размером 192 × 208 пикселей в девять рядов.

Чтобы пересобрать [таблицу WebP](vibecat/spritesheet.webp), GIF-превью и архив, установите [uv](https://docs.astral.sh/uv/) и выполните из корня репозитория

```sh
uv run --with pillow==13.0.0 python build.py
```

## Благодарности

VibeCat — форк [Snikimonkd/peka](https://github.com/Snikimonkd/peka). У Пеки позаимствована структура пакета. Котёнок нарисован по мотивам мема про кота в наушниках. В архив VibeCat входят только манифест и спрайты котёнка.
