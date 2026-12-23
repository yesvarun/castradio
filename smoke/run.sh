set -x
mkdir -p out
curl -s https://yesvarun.github.io/.well-known/assetlinks.json > out/assetlinks.txt
for u in https://archive.org/download/OSHO-BhaktiSutra-Hindi-Audio/OSHO-Bhakti_Sutra_01.mp3 https://archive.org/download/shell_osho/OSHO-Tao_Upanishad_001.mp3; do curl -sL -r 0-1000 -o /dev/null -w "$u %{http_code} %{content_type}\n" $u; done > out/audio.txt
curl -sL -o app.apk https://github.com/yesvarun/castradio/releases/download/apk-latest/OshoRadio.apk
adb shell 'echo "chrome --disable-fre --no-first-run --no-default-browser-check" > /data/local/tmp/chrome-command-line'
adb shell am set-debug-app --persistent com.android.chrome
adb install app.apk > out/install.txt 2>&1
adb logcat -c
adb shell am start -W -n com.yesvarun.oshoradio/com.google.androidbrowserhelper.trusted.LauncherActivity > out/start.txt
sleep 40; adb exec-out screencap -p > out/1-open.png
adb shell uiautomator dump /sdcard/u.xml; adb pull /sdcard/u.xml out/ui.xml
S=$(adb shell wm size | grep -oE '[0-9]+x[0-9]+' | tail -1); W=${S%x*}; H=${S#*x}
XY=$(python3 - <<'P'
import re
s=open('out/ui.xml').read()
m=re.search(r'<node[^>]*text="Play"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',s) or re.search(r'<node[^>]*(?:content-desc|resource-id)="(?:Play|playBtn)"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',s)
if m: a=list(map(int,m.groups())); print((a[0]+a[2])//2,(a[1]+a[3])//2)
P
)
[ -z "$XY" ] && XY="$((W/2)) $((H*42/100))"
echo "tap $XY of $S" > out/tap.txt; adb shell input tap $XY
sleep 25; adb exec-out screencap -p > out/2-play.png
adb shell input keyevent KEYCODE_HOME; sleep 20
adb shell dumpsys media_session | grep -E 'package=|state=PlaybackState|description=' > out/bg.txt
adb shell dumpsys audio | grep -iE 'player piid.*(started|paused)' | tail -8 >> out/bg.txt
adb shell cmd statusbar expand-notifications; sleep 3; adb exec-out screencap -p > out/3-bg.png
adb logcat -d | grep -iE 'FATAL|oshoradio|TWA|OriginVerif' | tail -40 > out/log.txt
true
