[app]
title = Tip Calculator
package.name = tipcalculator
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,txt,md

version = 1.0
requirements = python3,kivy

orientation = portrait
fullscreen = 0
android.permissions =
android.api = 35
android.minapi = 23
android.ndk = 25b
android.ndk_path = /home/runner/.buildozer/android/platform/android-sdk/ndk/25.2.9519653
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

android.sdk_path = /home/runner/.buildozer/android/platform/android-sdk
android.skip_update = True

[buildozer]
log_level = 2
warn_on_root = 1
