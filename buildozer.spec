[app]
title = Locker
package.name = locker
package.domain = org.test
version = 0.1
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav,ttf,flag
requirements = python3,kivy==2.3.0,pyjnius,android
orientation = portrait
fullscreen = 1

android.permissions = SYSTEM_ALERT_WINDOW,REQUEST_IGNORE_BATTERY_OPTIMIZATIONS,WAKE_LOCK
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a
android.accept_sdk_license = True
p4a.branch = develop
