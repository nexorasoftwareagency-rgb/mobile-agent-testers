#!/usr/bin/env bash
# Gestures in the mobile browser, positions in CSS pixels (as read on screen.py images).
#   gesture.sh tap X Y | long-press X Y | swipe X1 Y1 X2 Y2 | scroll down|up
#   gesture.sh choose X Y "option" (a drop-down list) | back (closes a tab the site opened) | enter | reload | url URL
# Android phones (Chromium) get real touch events. On iPhones (WebKit) scroll and swipe move
# what a finger would move, with script, and a long press is a pointer held down.
#
# It runs under `bash gesture.sh …` AND `python3 gesture.sh …`. A model that writes the
# interpreter of the neighbouring command used to be denied, and a denied call ends the
# session with no report - so the tool answers either way. The line below is a command for
# bash and a string for python; the work itself is in gesture_body.py.
# shellcheck disable=SC2093  # the exec IS the point: this file is a polyglot
''''exec sh -c 'for p in python3 python; do if command -v "$p" >/dev/null 2>&1 && "$p" -c "import sys" >/dev/null 2>&1; then s=$1; shift; exec "$p" -- "$s" "$@"; fi; done; echo "no working python3 on PATH" >&2; exit 49' sh "$0" "$@" # '''
import gesture_body
