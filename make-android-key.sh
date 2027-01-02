#!/bin/bash
# 안드로이드 서명 열쇠를 대표님 컴퓨터(맥 터미널)에서 만들어요. 비밀번호는 화면에 안 보이고, 어디에도 보내지 않아요.
set -e; umask 077; D="$HOME/페이트포지열쇠"; [ -e "$D/up.p12" ] && { echo "이미 있어요: $D"; exit 1; }; mkdir -p "$D"; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
read -rsp "새 비밀번호 (8자 이상): " P; echo; read -rsp "한 번 더: " Q; echo; [ "$P" = "$Q" ] && [ ${#P} -ge 8 ] || { echo "비밀번호가 다르거나 짧아요. 다시 실행해 주세요"; exit 1; }
openssl req -x509 -newkey rsa:4096 -sha256 -nodes -days 10950 -subj "/CN=fateforge" -keyout "$T/k" -out "$T/c" 2>/dev/null
P="$P" openssl pkcs12 -export -name fateforge -inkey "$T/k" -in "$T/c" -out "$D/up.p12" -passout env:P
base64 < "$D/up.p12" | tr -d '\n' > "$D/github에_붙일_글.txt"
echo "됐어요. $D 폴더를 꼭 따로 보관해 주세요. 잃어버리면 구글에 새 열쇠를 신청해야 해요."
