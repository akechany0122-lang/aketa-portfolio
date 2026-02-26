const fs = require('fs');

const groups = ['title', 'passpeople', 'jagda', 'ieicon', 'chany', 'susi', 'home', 'natto', 'suihanki', 'ac', 'mikanten', 'palette', 'kimono'];
const counts = { title: 3, passpeople: 12, jagda: 4, ieicon: 8, chany: 10, susi: 10, home: 8, natto: 8, suihanki: 8, ac: 4, mikanten: 8, palette: 6, kimono: 6 };

let output = 'const portfolioData = [\n';

for (const g of groups) {
    for (let i = 1; i <= counts[g]; i++) {
        let filename = g === 'title' ? `title${i}.png` : `${i}.png`;
        let groupName = g.charAt(0).toUpperCase() + g.slice(1);
        let titleName = `${groupName} - Image ${i}`;
        
        let item = `    {
        group: "${groupName}",
        title: "${titleName}",
        subtitle: "",
        image: "pages/${g}/${filename}",
        desc: ""`;
        
        if (g === 'passpeople' && i === counts[g]) {
            item += `,
        type: "video",
        videoUrl: "pages/passpeople/movie.mp4",
        qrImage: "https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=pages/passpeople/movie.mp4"`;
        }
        item += `\n    }`;
        
        if (g !== groups[groups.length - 1] || i !== counts[g]) {
            item += ',';
        }
        output += item + '\n';
    }
}
output += '];\n';

fs.writeFileSync('generated_data.txt', output);
