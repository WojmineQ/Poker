[app]
title = Poker
package.name = pokerholdem
package.domain = org.poker
source.dir = .
source.include_exts = py,png
source.exclude_dirs = .venv,.idea,.github,bin,android_extra,__pycache__
version = 1.0
requirements = python3
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png

# aplikacja = okno WebView + serwer w Pythonie
p4a.bootstrap = webview
p4a.port = 5000

android.api = 33
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.wakelock = True
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE,CHANGE_WIFI_MULTICAST_STATE,WAKE_LOCK
android.extra_manifest_application_arguments = ./android_extra/application_args.xml

[buildozer]
log_level = 2
warn_on_root = 0
