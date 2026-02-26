import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

old_video = '''        <div class="video-wrapper">
            <video id="fullscreen-video" controls>
                <source src="" type="video/mp4">
                Your browser does not support the video tag.
            </video>
        </div>'''

new_video = '''        <div class="video-wrapper">
            <video id="fullscreen-video" controls loop playsinline>
                <source src="" type="video/mp4">
                Your browser does not support the video tag.
            </video>
        </div>'''

content = content.replace(old_video, new_video)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
