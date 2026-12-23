mkdir -p out
U='https://machinet.netlify.app/api/page?d=15&m=8&y=1890&n=Rampura+Phul&t=Bathinda&s=Punjab&c=India&cc=in'
for i in $(seq 15); do curl -s https://machinet.netlify.app/ | grep -q '/api/page' && break; sleep 10; done
for i in 1 2; do curl -s -D - -w '\nTIME %{time_total}\n' "$U"; done > out/r.txt
curl -s -o /dev/null -w 'old function %{http_code}\n' -X POST -d '{"prompt":"hi"}' https://machinet.netlify.app/.netlify/functions/ask >> out/r.txt
