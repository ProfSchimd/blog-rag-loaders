# Transform txt to HTML converting each line into
# a list item <li> in an unordered list <ol>

from string import Template

template = Template("""<html>
  <head>
    <title>${title}</title>
  </head>
  <body>
  <h1>Cat Facts</h1>
  <ul>
    ${items}
  </ul>
  </body>
</html>""")

d = {
    "title": "Cat Facts",
    "items": ""
}

with open("cat-facts.txt") as f:
    for line in f:
        d["items"] += f"<li>{line}</li>\n"
        
with open("cat-facts.html", "w") as f:
    f.write(template.substitute(d))
