
[app]

title = EDICTIL
package.name = edictil
package.domain = org.edictil

source.dir = .
source.include_exts = py,txt,png,jpg,kv

version = 1.0.3

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.permissions = INTERNET

android.api = 35
android.minapi = 23
android.ndk_api = 23
android.ndk = 27c
android.archs = arm64-v8a

android.accept_sdk_license = True
android.skip_update = True

p4a.bootstrap = sdl2

[buildozer]

log_level = 2
warn_on_root = 1
