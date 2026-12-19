#!/bin/bash
# usage: oga_page.sh slug -> prints license + file urls (non-css/js/styles)
slug=$1
h=$(curl -s -m 30 https://opengameart.org/content/$slug)
lic=$(echo "$h" | grep -o "license-name'>[^<]*" | head -3 | sed "s/license-name'>//" | tr '\n' ',')
echo "$slug | $lic"
echo "$h" | grep -o 'https://opengameart.org/sites/default/files/[^"'"'"' ]*' | grep -v -e '/css/' -e '/js/' -e '/styles/' -e license_images -e '\.png' -e '\.jpg' -e '\.gif' | sort -u | sed 's/^/  /'
