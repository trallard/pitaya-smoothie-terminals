#!/usr/bin/env bash
# Prints the sample shown in the README screenshots.
# The output is fixed text, so every screenshot shows the same thing
# whatever machine takes it. Only the theme changes.

e=$'\e'
reset="${e}[0m"
bold="${e}[1m"
red="${e}[31m" green="${e}[32m" yellow="${e}[33m"
blue="${e}[34m" magenta="${e}[35m" cyan="${e}[36m" white="${e}[37m"
bright_black="${e}[90m"

# A prompt, followed by a command if one is given.
prompt() {
  printf '%s~/pitaya-smoothie%s on %smain%s %s❯%s ' \
    "$magenta" "$reset" "$blue" "$reset" "$green" "$reset"
  [[ -n $1 ]] && printf '%s\n' "$1"
}

prompt "git status --short"
printf ' %sM%s README.md\n' "$yellow" "$reset"
printf '%sA%s  warp/pitaya-neon.yaml\n' "$green" "$reset"
printf '%sD%s  pitaya-smoothie.itermcolors\n' "$red" "$reset"
printf '%s??%s scripts/screenshots/\n' "$red" "$reset"
echo

prompt "ls"
printf '%s%salacritty%s  %s%sghostty%s  %s%siterm2%s  %sLICENSE%s  %sREADME.md%s  %s%sscripts%s  %s%swarp%s\n' \
  "$bold" "$blue" "$reset" "$bold" "$blue" "$reset" "$bold" "$blue" "$reset" \
  "$white" "$reset" "$white" "$reset" "$bold" "$blue" "$reset" "$bold" "$blue" "$reset"
echo

prompt "pytest"
printf '%stests/test_themes.py%s %s........%s%sF%s %s[100%%]%s\n' \
  "$white" "$reset" "$green" "$reset" "$red" "$reset" "$cyan" "$reset"
printf '%sFAILED%s tests/test_themes.py::test_cursor_is_pink - %sAssertionError%s\n' \
  "$red" "$reset" "$yellow" "$reset"
printf '%s===%s %s8 passed%s, %s1 failed%s in 0.42s %s===%s\n' \
  "$red" "$reset" "$green" "$reset" "$red" "$reset" "$red" "$reset"
printf '%s# Comments and hints use bright black%s\n' "$bright_black" "$reset"
echo

# Every ANSI colour: normal on the first row, bright on the second,
# then each colour as a background.
names=(black red green yellow blue magenta cyan white)
for row in 30 90; do
  for i in 0 1 2 3 4 5 6 7; do
    printf '%s[%dm%-9s%s' "$e" $((row + i)) "${names[$i]}" "$reset"
  done
  echo
done
for row in 40 100; do
  for i in 0 1 2 3 4 5 6 7; do
    printf '%s[%dm         %s' "$e" $((row + i)) "$reset"
  done
  echo
done
echo

# End on an empty prompt, so the screenshot shows the cursor.
prompt
