#!/bin/bash
cd /home/claude/site-repo && for f in /home/claude/site/v2/*; do case "$(basename $f)" in build.py|__pycache__) ;; *) cp "$f" _fonte/site/ ;; esac; done && mkdir -p _fonte/tools && cp /home/claude/site/tools/* _fonte/tools/ && for f in $(find _fonte -name "*.html"); do grep -q 'name="robots"' "$f" || { if grep -q '<head\(\s[^>]*\)\?>' "$f"; then sed -i '0,/<head\(\s[^>]*\)\?>/s//&<meta name="robots" content="noindex">/' "$f"; else sed -i '1i <meta name="robots" content="noindex">' "$f"; fi; }; done && git add -A && git -c user.name="Rielson Fragoso" -c user.email="rielsonfragoso@users.noreply.github.com" commit -qm "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012HgkBVM2VXHLysW3H26MLv" && git -c push.negotiate=true push -q origin main && git log --oneline -1
