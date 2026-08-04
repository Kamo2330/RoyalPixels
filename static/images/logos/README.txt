LOGO FILES — RoyalPixels
========================

Put client logo images in this folder.

RECOMMENDED FILES
  logo.png      — main nav logo (use this when client sends a picture)
  logo.svg      — vector logo (scalable, best quality)
  favicon.ico   — small browser tab icon (optional)
  logo-white.png — white version for dark headers (optional)

GOOD LOGO FILE RULES
  • PNG with transparent background (not white box around logo)
  • At least 200px wide
  • Name files clearly: logo.png, bloom-events-logo.png

HOW TO UPDATE THE SITE
  1. Save client's logo as logo.png in this folder (replace or rename in base.html)
  2. Open templates/base.html — find the <img class="brand-logo">
  3. Change alt text to client business name
  4. Refresh browser — adjust height in CSS if too big/small (.brand-logo in styles.css)

NEW CLIENT (copied project)
  Replace logo.png with their file
  Or use: logos/bloom-events.png and update {% static 'images/logos/bloom-events.png' %}
