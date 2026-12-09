#!/bin/sh
# Print _build/cv.html to assets/Shams_Ullah_Baig_CV.pdf with headless Chrome. Run from the repo root.
set -e
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$PWD/assets/Shams_Ullah_Baig_CV.pdf" "file://$PWD/_build/cv.html"
echo "wrote assets/Shams_Ullah_Baig_CV.pdf"
