#!/bin/bash
# Rebuild the dashboard: fetch the register with the ppr-ireland parser, then inline the data.
set -e
ACTOR=${ACTOR:-$HOME/Claude/code/apify-actors/ppr-ireland}
(cd "$ACTOR" && .venv/bin/python "$OLDPWD/build_data.py" "$OLDPWD/data.json")
python3 - <<'PY'
import json
data = json.load(open('data.json'))
# Escape characters that could end the inline <script> or break JS parsing.
safe = json.dumps(data).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
open('index.html', 'w').write(open('template.html').read().replace('/*DATA*/null', safe))
PY
echo "index.html rebuilt"
