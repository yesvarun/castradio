set -x
mkdir -p out
curl -s -D - https://machinet.netlify.app/.well-known/assetlinks.json > out/links.txt
curl -sL -o app.apk https://github.com/yesvarun/time-machine-/releases/download/apk-latest/TimeMachine.apk; sha256sum app.apk > out/sha.txt
adb install app.apk; adb emu geo fix 75.2397 30.2745
adb shell settings put secure location_mode 3
echo "chrome --disable-fre --no-first-run --no-default-browser-check" > c; adb push c /data/local/tmp/chrome-command-line; adb shell am set-debug-app --persistent com.android.chrome
adb shell pm grant com.android.chrome android.permission.POST_NOTIFICATIONS
adb shell am start -a android.intent.action.VIEW -d https://machinet.netlify.app/ com.android.chrome; sleep 40
adb shell input keyevent KEYCODE_HOME; sleep 3; adb exec-out screencap -p > out/0-home.png
L="-a android.intent.action.MAIN -c android.intent.category.LAUNCHER -f 0x10200000 -n com.yesvarun.timemachine/com.google.androidbrowserhelper.trusted.LauncherActivity"
adb shell am start -W $L; sleep 25; adb exec-out screencap -p > out/1-open.png
adb shell uiautomator dump /sdcard/u.xml; adb pull /sdcard/u.xml u.xml
tapt(){ python3 - "$1" <<'P'
import re,sys
s=open('u.xml').read()
for n in re.findall(r'<node[^>]*>',s):
    if re.search(sys.argv[1],n):
        a=list(map(int,re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',n).groups())); print((a[0]+a[2])//2,(a[1]+a[3])//2); break
P
}
XY=$(tapt 'Use my location'); echo "gps $XY" > out/taps.txt; adb shell input tap ${XY:-540 640}; sleep 5; adb emu geo fix 75.2397 30.2745; adb exec-out screencap -p > out/2-ask.png
for i in 1 2 3 4 5; do adb shell uiautomator dump /sdcard/u.xml; adb pull /sdcard/u.xml u.xml; XY=$(tapt '(text|content-desc)="(While using the app|Allow|Allow this time|Allow while visiting the site|Continue|Turn on|OK)"'); echo "allow$i $XY" >> out/taps.txt; [ -n "$XY" ] && adb shell input tap $XY; for k in 1 2 3 4 5; do adb emu geo fix 75.239$k 30.274$k; sleep 2; done; done
sleep 15; adb exec-out screencap -p > out/3-gps.png
true
# rerun
