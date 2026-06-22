# Калькулятор чаевых для Android

Это Android-совместимая версия исходного `tkinter`-приложения. Desktop-библиотека `tkinter` заменена на Kivy, потому что `tkinter` не подходит для обычной сборки APK.

## Что внутри

- `main.py` – Android-совместимое приложение на Kivy.
- `buildozer.spec` – конфиг сборки APK через Buildozer.
- `original_tkinter_1.py` – исходный файл без изменений.
- `.github/workflows/build-apk.yml` – сборка APK через GitHub Actions.
- `build_apk_linux.sh` – локальная сборка на Linux.

## Как собрать APK локально на Linux

```bash
cd tip_calculator_android_project
python3 -m pip install --upgrade pip
python3 -m pip install buildozer cython
sudo apt-get update
sudo apt-get install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo6 cmake libffi-dev libssl-dev
buildozer -v android debug
```

После сборки APK будет лежать в папке:

```text
bin/*.apk
```

## Сборка через GitHub Actions

1. Создай новый репозиторий на GitHub.
2. Загрузи туда все файлы из этой папки.
3. Открой вкладку `Actions`.
4. Запусти workflow `Build Android APK`.
5. Готовый APK появится в артефактах сборки.

