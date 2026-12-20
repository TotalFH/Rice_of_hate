#!/bin/sh
# мини-эквалайзер cava для waybar: печатает строку ▁▂▃▄▅▆▇█, пусто — когда тишина
conf=$(mktemp /tmp/waybar-cava.XXXXXX)
fifo="$conf.fifo"; mkfifo "$fifo"
cat > "$conf" <<CONF
[general]
bars = 14
framerate = 30
sleep_timer = 2
[input]
method = pulse
source = auto
[output]
method = raw
raw_target = /dev/stdout
data_format = ascii
ascii_max_range = 7
bar_delimiter = 59
frame_delimiter = 10
[smoothing]
noise_reduction = 77
CONF
cava -p "$conf" > "$fifo" &
cpid=$!
trap 'kill $cpid 2>/dev/null; rm -f "$conf" "$fifo"; exit 0' EXIT INT TERM HUP
sed -u '
  s/;$//
  /^\(0;\)*0$/ { s/.*//; b }
  s/;//g
  y/01234567/▁▂▃▄▅▆▇█/
' < "$fifo"
