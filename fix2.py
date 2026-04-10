import re

with open('code.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all google images with ./screen.png
content = re.sub(r'src="https://lh3\.googleusercontent\.com/[^"]+"', 'src="./screen.png"', content)

# Confirm Book Free Demo buttons are correct.
# They should already be href="#demo", but let's make sure.
content = content.replace('href="https://wa.me/919849778471?text=I%20want%20to%20book%20a%20demo%20class" target="_blank" style="">\n            Book Free Demo', 'href="#demo" style="">\n            Book Free Demo')
content = content.replace('href="https://wa.me/919849778471?text=I%20want%20to%20book%20a%20demo%20class" target="_blank" style="">\n                    Book Free Demo Class', 'href="#demo" style="">\n                    Book Free Demo Class')

# Make sure Book My Free Demo Class button is still a submit button for the form, which submits to WhatsApp. Yes, they said "When user fills demo/contact form and clicks submit -> Redirect to WhatsApp".
# "Book Free Demo button behavior: keep current behavior (scroll to demo section). Do NOT connect it to WhatsApp"
# This perfectly lines up.

with open('code.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed images")
