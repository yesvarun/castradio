set -x
mkdir -p out
curl -sL -o app.apk https://github.com/yesvarun/castradio/releases/download/apk-latest/OshoRadio.apk
curl -sL -o lekh.apk https://github.com/yesvarun/Lekh/releases/download/apk-latest/Lekh.apk
adb shell dumpsys package com.android.chrome | grep versionName > out/info.txt
adb install app.apk; adb install lekh.apk
shot(){ adb exec-out screencap -p > out/$1.png; adb shell dumpsys activity activities | grep -E 'topResumedActivity|ResumedActivity' | head -2 | sed "s/^/$1 /" >> out/info.txt; }
L=com.google.androidbrowserhelper.trusted.LauncherActivity
adb logcat -G 16M; adb logcat -c
adb shell am start -W -n com.yesvarun.oshoradio/$L; sleep 25; shot A-osho-cold
adb logcat -d > out/A.log
adb shell am force-stop com.yesvarun.oshoradio; adb shell am force-stop com.yesvarun.lekh
adb shell am start -W -n com.yesvarun.lekh/$L; sleep 25; shot B-lekh
# Chrome once by itself, through its first-run screens
echo "chrome --disable-fre --no-first-run --no-default-browser-check" > c; adb push c /data/local/tmp/chrome-command-line; adb shell am set-debug-app --persistent com.android.chrome
adb shell am start -a android.intent.action.VIEW -d https://yesvarun.github.io/castradio/index.html com.android.chrome; sleep 45; shot C-chrome
adb shell input keyevent KEYCODE_HOME; adb shell am force-stop com.yesvarun.oshoradio; sleep 3; adb logcat -c
adb shell am start -W -n com.yesvarun.oshoradio/$L; sleep 35; shot D-osho-warm
adb logcat -d > out/D.log
adb shell input tap 540 1000; sleep 20; shot E-tap
adb shell input keyevent KEYCODE_HOME; sleep 15
adb shell dumpsys media_session | grep -A14 'com.android.chrome' > out/bg.txt; adb shell dumpsys audio | grep -iE 'state:(started|paused)' >> out/bg.txt
adb shell cmd statusbar expand-notifications; sleep 3; shot F-bg
for f in A D; do grep -iE 'chrom|cr_|TWA|oshoradio|CustomTab|FATAL|ANR|AndroidRuntime' out/$f.log | grep -vE 'Finsky|AiAi|artd|dex2oat' | head -250 > out/$f.txt; done; rm out/*.log
true
