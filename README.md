# QR Code Generator (Python + HTML)

This is a simple QR Code Generator using **Python CGI** and **HTML/CSS**.  
Users enter a URL, and the script generates a QR image and displays it in the browser.

---

## 📦 Requirements

Install required Python packages:

```bash
pip install qrcode[pil]
pip install pillow

## Folder strucure
project/
│
├── index.html
│
├── qrcodes/          # QR images will be saved here
│
└── cgi-bin/
    └── generate.py   # Python CGI script

## to run
python3 -m http.server --cgi 8000