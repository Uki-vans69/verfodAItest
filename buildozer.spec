[app]

title = VerfodAI
package.name = verfodai
package.domain = org.verfodai

source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,wav,ttf,atlas

version = 1.0

requirements = python3,kivy,pyjnius

orientation = portrait
fullscreen = 1

[buildozer]

log_level = 2
warn_on_root = 1

[android]

android.archs = arm64-v8a
android.api = 35
android.minapi = 23
android.accept_sdk_license = True
