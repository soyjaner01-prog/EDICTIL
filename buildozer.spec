[app]

title = EDICTIL-IA
package.name = edictilia
package.domain = org.edictil

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,txt
version = 0.1

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.build_tools_version = 33.0.2
android.sdk = /usr/local/lib/android/sdk
android.ndk = 25.2.9519653
android.ndk_path = /usr/local/lib/android/sdk/ndk/25.2.9519653
android.private_storage = True
android.archs = arm64-v8a
android.allow_backup = True
android.accept_sdk_license = True

p4a.branch = master

[buildozer]

log_level = 2
warn_on_root = 1
