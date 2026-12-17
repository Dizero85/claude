// HTML -> PDF with Playwright. Usage: NODE_PATH=$(npm root -g) node pdf.js <in.html> <out.pdf>
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
await p.goto('file://' + process.argv[2]); await p.pdf({ path: process.argv[3], format: 'Letter', margin: {top:'0.6in',bottom:'0.6in',left:'0.7in',right:'0.7in'} });
await b.close(); })();
