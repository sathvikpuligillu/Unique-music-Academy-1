import re

with open('code.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Navigation Menu
nav_target = """<a class="text-slate-600 hover:text-primary transition-colors" href="#courses" style=""><br/></a>
<a class="text-slate-600 hover:text-primary transition-colors" href="#achievements" style=""><br/></a>
<a class="text-slate-600 hover:text-primary transition-colors" href="#demo" style=""><br/></a>
<a class="text-slate-600 hover:text-primary transition-colors" href="#contact" style=""><br/></a>"""

nav_replacement = """<a class="text-slate-600 hover:text-primary transition-colors" href="#" style="">Home</a>
<a class="text-slate-600 hover:text-primary transition-colors" href="#achievements" style="">Achievements</a>
<a class="text-slate-600 hover:text-primary transition-colors" href="#courses" style="">Courses</a>
<a class="text-slate-600 hover:text-primary transition-colors" href="#gallery" style="">Gallery</a>
<a class="text-slate-600 hover:text-primary transition-colors" href="#testimonials" style="">Reviews</a>
<a class="text-slate-600 hover:text-primary transition-colors" href="#contact" style="">Contact</a>"""

content = content.replace(nav_target, nav_replacement)

# 2. WhatsApp Button in Navigation and Hero 
content = content.replace('href="#demo" style="">\n            Book Free Demo', 'href="https://wa.me/919849778471?text=I%20want%20to%20book%20a%20demo%20class" target="_blank" style="">\n            Book Free Demo')
content = content.replace('href="#demo" style="">\n                    Book Free Demo Class', 'href="https://wa.me/919849778471?text=I%20want%20to%20book%20a%20demo%20class" target="_blank" style="">\n                    Book Free Demo Class')
content = content.replace('href="https://wa.me/919849778471" style="">\n<span class="material-symbols-outlined" style="">chat</span>\n                    Chat on WhatsApp', 'href="https://wa.me/919849778471?text=Hello%2C%20I%20want%20to%20know%20more%20about%20Unique%20Music%20Academy" target="_blank" style="">\n<span class="material-symbols-outlined" style="">chat</span>\n                    Chat on WhatsApp')

# Floating button
content = content.replace('href="https://wa.me/919849778471" style="">\n<span class="material-symbols-outlined text-3xl" style=\'font-variation-settings: "FILL" 1;\'>chat</span>', 'href="https://wa.me/919849778471?text=Hello%2C%20I%20want%20to%20know%20more%20about%20Unique%20Music%20Academy" target="_blank" style="">\n<span class="material-symbols-outlined text-3xl" style=\'font-variation-settings: "FILL" 1;\'>chat</span>')

# Footer button
content = content.replace('href="https://wa.me/919849778471" style="">\n<span class="material-symbols-outlined text-xl" style="">chat</span>', 'href="https://wa.me/919849778471?text=Hello%2C%20I%20want%20to%20know%20more%20about%20Unique%20Music%20Academy" target="_blank" style="">\n<span class="material-symbols-outlined text-xl" style="">chat</span>')


# 3. Form Submission
form_target = """<form class="grid grid-cols-1 md:grid-cols-2 gap-6">
<div class="space-y-2">
<label class="text-sm font-bold text-slate-700 ml-1" style="">Student Name</label>
<input class="w-full bg-white border-slate-200 rounded-2xl p-4 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-all" placeholder="Enter name" type="text"/>
</div>
<div class="space-y-2">
<label class="text-sm font-bold text-slate-700 ml-1" style="">Phone Number</label>
<input class="w-full bg-white border-slate-200 rounded-2xl p-4 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-all" placeholder="+91 00000 00000" type="tel"/>
</div>"""

form_replacement = """<form class="grid grid-cols-1 md:grid-cols-2 gap-6" onsubmit="event.preventDefault(); window.open('https://wa.me/919849778471?text=Name:%20' + encodeURIComponent(document.getElementById('studentName').value) + ',%20Phone:%20' + encodeURIComponent(document.getElementById('studentPhone').value) + ',%20I%20want%20to%20book%20a%20demo%20class', '_blank');">
<div class="space-y-2">
<label class="text-sm font-bold text-slate-700 ml-1" style="">Student Name</label>
<input id="studentName" class="w-full bg-white border-slate-200 rounded-2xl p-4 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-all" placeholder="Enter name" type="text" required/>
</div>
<div class="space-y-2">
<label class="text-sm font-bold text-slate-700 ml-1" style="">Phone Number</label>
<input id="studentPhone" class="w-full bg-white border-slate-200 rounded-2xl p-4 focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-all" placeholder="+91 00000 00000" type="tel" required/>
</div>"""
content = content.replace(form_target, form_replacement)

# 4. Phone Number Click
phone_target = """<h4 class="font-bold text-lg mb-1" style="">Phone</h4>
<p class="text-slate-600 leading-relaxed" style="">+91 98497 78471, +91 70131 57953</p>"""

phone_replacement = """<h4 class="font-bold text-lg mb-1" style="">Phone</h4>
<p class="text-slate-600 leading-relaxed" style="">
    <a href="tel:+919849778471" class="hover:text-primary transition-colors">+91 98497 78471</a>,
    <a href="tel:+917013157953" class="hover:text-primary transition-colors">+91 70131 57953</a>
</p>"""
content = content.replace(phone_target, phone_replacement)

# 5. YouTube Integration
content = content.replace('href="https://youtube.com/@classicalguide7661"', 'href="https://youtube.com/@classicalguide7661?si=DiMOY7reStsPKYNm"')
content = content.replace('href="#" style="">\n<span class="material-symbols-outlined text-xl" style="">play_circle</span>', 'href="https://youtube.com/@classicalguide7661?si=DiMOY7reStsPKYNm" target="_blank" style="">\n<span class="material-symbols-outlined text-xl" style="">play_circle</span>')

# 6. Google Map Integration
map_target = """<div class="rounded-3xl overflow-hidden shadow-2xl relative min-h-[400px] bg-slate-200 group">
<div class="absolute inset-0 flex flex-col items-center justify-center text-center p-8 bg-slate-100">
<span class="material-symbols-outlined text-6xl text-slate-300 mb-6 group-hover:scale-110 transition-transform" style="">map</span>
<p class="text-xl font-bold text-slate-700 mb-6" style="">Janapriya West City, Miyapur</p>
<a class="bg-primary text-white px-8 py-4 rounded-xl font-bold hover:shadow-lg transition-all inline-flex items-center gap-2" href="https://maps.app.goo.gl/T2H5mfNBtpGgCGhK8?g_st=ac" style="" target="_blank">
                        Open in Google Maps
                        <span class="material-symbols-outlined text-sm" style="">open_in_new</span>
</a>
</div>
</div>"""

map_replacement = """<a href="https://www.google.com/maps/search/?api=1&query=5-74,+Janapriya+West+City,+HMT+Road,+Miyapur,+Hyderabad,+Telangana+500049" target="_blank" class="rounded-3xl overflow-hidden shadow-2xl relative min-h-[400px] bg-slate-200 group block cursor-pointer">
<div class="absolute inset-0 flex flex-col items-center justify-center text-center p-8 bg-slate-100/50 hover:bg-slate-100/90 transition-colors">
<span class="material-symbols-outlined text-6xl text-slate-300 mb-6 group-hover:scale-110 transition-transform" style="">map</span>
<p class="text-xl font-bold text-slate-700 mb-6" style="">Janapriya West City, Miyapur</p>
<div class="bg-primary text-white px-8 py-4 rounded-xl font-bold hover:shadow-lg transition-all inline-flex items-center gap-2" style="">
                        Open in Google Maps
                        <span class="material-symbols-outlined text-sm" style="">open_in_new</span>
</div>
</div>
</a>"""
content = content.replace(map_target, map_replacement)


# 7. Image & UI fixes (Gallery)
# Removing aspect-[4/3] and turning them into regular divs, removing bg-slate-100 which created empty blocks, and fixing object-cover to just display the full image naturally
content = content.replace('<div class="aspect-[4/3] rounded-2xl overflow-hidden bg-slate-100 group">', '<div class="rounded-2xl overflow-hidden group flex items-center justify-center">')
content = content.replace('<div class="aspect-[4/3] rounded-2xl overflow-hidden bg-slate-100 group lg:col-span-1">', '<div class="rounded-2xl overflow-hidden group flex items-center justify-center lg:col-span-1">')

# change w-full h-full object-cover for gallery images to w-full h-auto so they don't get cropped
content = re.sub(r'class="w-full h-full object-cover group-hover:scale-110', 'class="w-full h-auto object-contain group-hover:scale-110', content)

with open('code.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done")
