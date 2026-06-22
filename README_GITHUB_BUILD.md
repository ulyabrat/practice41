# Сборка APK через GitHub Actions

1. Загрузите содержимое этой папки в корень GitHub-репозитория.
2. Убедитесь, что `main.py`, `buildozer.spec` и `.github/workflows/build-apk.yml` лежат именно в корне проекта.
3. Откройте вкладку `Actions`.
4. Выберите `Build Android APK`.
5. Нажмите `Run workflow`.
6. После успешной сборки скачайте артефакт `tip-calculator-debug-apk`.

Важно: этот workflow не использует `android-actions/setup-android`, потому что на некоторых runner он падает на `sdkmanager`. Android SDK устанавливается вручную в папку Buildozer.
