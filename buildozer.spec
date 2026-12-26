[app]
title = My Shop
package.name = myshop
package.domain = org.example
source.dir = src
source.include_exts = py,png,jpg,jpeg,gif,webp,json,txt
version = 0.1
requirements = python3
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/logo.png
android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.accept_sdk_license = True
android.archs = arm64-v8a
android.no-byte-compile-python = True
p4a.hook = p4a_hook.py
p4a.bootstrap = webview
p4a.port = 5000

[buildozer]
log_level = 2
warn_on_root = 1
