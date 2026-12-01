#!/bin/bash
# Rebuild the dashboard: fetch the register with the ppr-ireland parser, then inline the data.
set -e
ACTOR=${ACTOR:-$HOME/Claude/code/apify-actors/ppr-ireland}
(cd "$ACTOR" && .venv/bin/python "$OLDPWD/build_data.py" "$OLDPWD/data.json")
python3 -c "t=open('template.html').read(); open('index.html','w').write(t.replace('/*DATA*/null', open('data.json').read()))"
echo "index.html rebuilt"
