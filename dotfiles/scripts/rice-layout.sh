#!/usr/bin/env bash
# Райс-раскладка 2×2 на свободном воркспейсе niri:
#   fastfetch | btop
#   cava      | терминал
# Повторный запуск — просто переходит к уже открытой раскладке.
set -u
nm() { niri msg "$@"; }
wid() {  # id окна по app-id
  nm -j windows | python3 -I -c "import sys,json;print(next((w['id'] for w in json.load(sys.stdin) if w['app_id']==sys.argv[1]),''))" "$1"
}
wait_win() {  # ждём появления окна, печатаем id
  local id
  for _ in $(seq 1 50); do id=$(wid "$1"); [ -n "$id" ] && { echo "$id"; return; }; sleep 0.1; done
}

# уже открыто — фокус туда
if id=$(wid rice-btop) && [ -n "$id" ]; then nm action focus-window --id "$id"; exit 0; fi

# первый пустой воркспейс (текущий, если он пуст)
ws=$(nm -j workspaces | python3 -I -c "
import sys,json
ws=sorted(json.load(sys.stdin),key=lambda w:w['idx'])
cur=[w for w in ws if w['is_focused']]
empty=[w for w in ws if w['active_window_id'] is None]
pick=cur[0] if cur and cur[0]['active_window_id'] is None else (empty[0] if empty else None)
print(pick['idx'] if pick else '')")
[ -n "$ws" ] && nm action focus-workspace "$ws"

spawn() {  # $1 app-id, остальное — команда
  local cls=$1; shift
  alacritty --class "$cls" ${FONT:+-o font.size=$FONT} -e "$@" >/dev/null 2>&1 &
  wait_win "$cls" >/dev/null
}

# левая колонка: fastfetch сверху, cava снизу
FONT=9 spawn rice-fetch zsh -c 'fastfetch; exec zsh'
spawn rice-cava  cava
nm action consume-or-expel-window-left
# правая колонка: btop сверху, терминал снизу
FONT=9 spawn rice-btop  btop
spawn rice-term  zsh
nm action consume-or-expel-window-left

nm action focus-column-first
