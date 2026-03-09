# Last time modified: 03/09/26
# Author: y44k0v

html_base = ""

with open("garbage.html", "r", encoding="utf-8") as website:
    html_base = website.read()

page_title = "MY First Python Website"

html_modified = html_base.replace("<title>Document", f"<title>{page_title}")

daisy_ui = """
<!-- Daisy UI -->
<link href="https://cdn.jsdelivr.net/npm/daisyui@5" rel="stylesheet" type="text/css" />
<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>

<!-- Daisy UI themes -->
<link href="https://cdn.jsdelivr.net/npm/daisyui@5/themes.css" rel="stylesheet" type="text/css" />
"""

html_modified = html_modified.replace("</head>", daisy_ui + "\n</head>")

theme = "cyberpunk"
html_modified = html_modified.replace(
    '<html lang="en">',
    f'<html lang="en" data-theme="{theme}">'
)

# DaisyUI elements as variables
nav_bar = """
<div class="navbar bg-base-100 shadow-sm">
  <div class="flex-1">
    <a class="btn btn-ghost text-xl">My Python Website</a>
  </div>
  <div class="flex-none">
    <ul class="menu menu-horizontal px-1">
      <li><a>Home</a></li>
      <li><a>About</a></li>
      <li><a>Contact</a></li>
    </ul>
  </div>
</div>
"""

hero_section = """
<div class="hero bg-base-200 min-h-screen">
  <div class="hero-content text-center">
    <div class="max-w-md">
      <h1 class="text-5xl font-bold">Hello there</h1>
      <p class="py-6">
        This website was modified using Python and DaisyUI components.
      </p>
      <button class="btn btn-primary">Get Started</button>
    </div>
  </div>
</div>
"""

card_section = """
<div class="card bg-base-100 w-96 shadow-xl mx-auto my-8">
  <div class="card-body">
    <h2 class="card-title">DaisyUI Card</h2>
    <p>This card was added above the closing body tag.</p>
    <div class="card-actions justify-end">
      <button class="btn btn-secondary">Read More</button>
    </div>
  </div>
</div>
"""

footer_section = """
<footer class="footer footer-center p-4 bg-base-300 text-base-content">
  <aside>
    <p>Copyright 2026 - Python DaisyUI Website</p>
  </aside>
</footer>
"""

# Combine new elements
new_elements = nav_bar + hero_section + card_section + footer_section

# Add all new elements above </body>
html_modified = html_modified.replace("</body>", new_elements + "\n</body>")

# Save into a new file
with open("index_new.html", "w", encoding="utf-8") as file:
    file.write(html_modified)

print("New file created: index_new.html")