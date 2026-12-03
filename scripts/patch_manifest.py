p = "android/app/src/main/AndroidManifest.xml"
s = open(p, encoding="utf-8").read()
feat = ('<uses-feature android:name="android.hardware.touchscreen" android:required="false" />\n'
        '    <uses-feature android:name="android.software.leanback" android:required="false" />\n'
        '    <application android:usesCleartextTraffic="true" android:banner="@drawable/banner"')
assert "<application" in s
s = s.replace("<application", feat, 1)
lau = '<category android:name="android.intent.category.LAUNCHER" />'
assert lau in s
s = s.replace(lau, lau + '\n                <category android:name="android.intent.category.LEANBACK_LAUNCHER" />', 1)
open(p, "w", encoding="utf-8").write(s)
print("manifest patched")
