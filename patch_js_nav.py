import re

with open('main.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# 1. Update the generateDOM function to insert nav links and track start pages
target = "let currentScrollGroup = null;"
nav_init = "    let currentScrollGroup = null;\n    let navHTML = '';\n    const groupStartPages = {};"

js_content = js_content.replace(target, nav_init)

# Inside the loop, collect starting page index
loop_target = '''        const sideClass = index % 2 === 0 ? 'page-right' : 'page-left';'''
loop_update = '''        const sideClass = index % 2 === 0 ? 'page-right' : 'page-left';
        
        if (item.group && !groupStartPages[item.group]) {
            groupStartPages[item.group] = index;
            navHTML += `<button class="nav-link" onclick="goToProject('${item.group}', ${index})">${item.group}</button>`;
        }'''

js_content = js_content.replace(loop_target, loop_update)

# At the end of generateDOM, inject nav HTML
end_target = "    flipBook.innerHTML = flipHTML;\n}"
end_update = "    flipBook.innerHTML = flipHTML;\n    const topNav = document.getElementById('top-nav');\n    if (topNav) topNav.innerHTML = navHTML;\n}"

if "if (topNav) topNav.innerHTML = navHTML;" not in js_content:
    js_content = js_content.replace(end_target, end_update)

# Add the goToProject helper globally
goToProject_func = '''
function goToProject(groupName, pageIndex) {
    switchView('flip');
    if (pageFlip) {
        setTimeout(() => {
            pageFlip.turnToPage(pageIndex);
        }, 100);
    }
}
'''
if "function goToProject" not in js_content:
    js_content += goToProject_func

with open('main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)
