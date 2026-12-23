set -x
mkdir -p out
curl -sL -o app.apk https://github.com/yesvarun/yesvarun.github.io/releases/download/osho-music/OshoMusic.apk
adb install app.apk
adb shell pm grant com.android.chrome android.permission.POST_NOTIFICATIONS
echo "chrome --disable-fre --no-first-run --no-default-browser-check" > c; adb push c /data/local/tmp/chrome-command-line; adb shell am set-debug-app --persistent com.android.chrome
adb shell am start -a android.intent.action.VIEW -d https://yesvarun.github.io/osho-music/ com.android.chrome; sleep 45
adb shell input keyevent KEYCODE_HOME; sleep 3
adb shell am start -W -a android.intent.action.MAIN -c android.intent.category.LAUNCHER -f 0x10200000 -n com.yesvarun.oshomusic/com.google.androidbrowserhelper.trusted.LauncherActivity; sleep 30
st(){ echo "== $1 $(adb shell date +%T)" >> out/bg.txt; adb shell dumpsys media_session | grep -A12 'package=com.android.chrome' >> out/bg.txt; adb shell dumpsys audio | grep -E 'AudioPlaybackConfiguration' | grep -v 'state:idle' >> out/bg.txt; adb shell dumpsys power | grep -E 'mWakefulness=' >> out/bg.txt; }
adb exec-out screencap -p > out/0-open.png; adb shell input tap 540 1130; sleep 25; adb exec-out screencap -p > out/0-play.png; st playing
adb shell input keyevent KEYCODE_HOME; sleep 30; st home
adb shell cmd statusbar expand-notifications; sleep 3; adb exec-out screencap -p > out/1-notif.png; adb shell cmd statusbar collapse
adb shell input keyevent KEYCODE_SLEEP; sleep 40; st screen-off
adb shell input keyevent KEYCODE_WAKEUP; adb shell wm dismiss-keyguard; sleep 2
adb shell am start -a android.intent.action.MAIN -c android.intent.category.LAUNCHER -f 0x10200000 -n com.yesvarun.oshomusic/com.google.androidbrowserhelper.trusted.LauncherActivity; sleep 8; adb exec-out screencap -p > out/2-back.png; st back
true
