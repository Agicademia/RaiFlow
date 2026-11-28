import re

css = open('raiflow/dashboard/src/style.css', encoding='utf-8').read()
js  = open('raiflow/dashboard/src/main.js',   encoding='utf-8').read()
src = open('raiflow/dashboard/index.src.html', encoding='utf-8').read()

# Replace --grad variable with explicit gradient for max browser compat
css = css.replace('background: var(--grad);', 'background: linear-gradient(135deg, #3b82f6, #8b5cf6);')

# Extract body content from source
body_match = re.search(r'<body>(.*?)</body>', src, re.DOTALL)
body_content = body_match.group(1).strip() if body_match else src

final = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>RaiFlow | AI Compliance Platform</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
""" + css + """
</style>
</head>
<body>
""" + body_content + """
<script>
""" + js + """
</script>
</body>
</html>"""

with open('raiflow/dashboard/index.html', 'w', encoding='utf-8', newline='\n') as f:
    f.write(final)

# Verify
script_count = len(re.findall(r'<script\b', final))
style_count  = len(re.findall(r'<style\b',  final))
print(f'Done. Size: {len(final)} bytes | <script> tags: {script_count} | <style> tags: {style_count}')
print(f'wizard-step hidden : {".wizard-step { display: none" in final}')
print(f'wizard-step active : {".wizard-step.active { display: block" in final}')
print(f'goStep defined     : {"function goStep" in final}')
print(f'validateStep1      : {"function validateStep1" in final}')
