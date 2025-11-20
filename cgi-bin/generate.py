#!/usr/bin/env python3

import cgi
import qrcode
import os
import datetime

print("Content-Type: text/html")
print()

form = cgi.FieldStorage()
url = form.getvalue("url")

timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
file_name = f"qr_{timestamp}.png"

save_folder = "/Users/anil/Desktop/qr-project/qrcodes"
save_path = os.path.join(save_folder, file_name)

# Create QR
qr = qrcode.make(url)
qr.save(save_path)

# HTML output
print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>QR Generated</title>

    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: "Poppins", sans-serif;
        }}

        body {{
            background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
            color: white;
        }}

        .container {{
            width: 420px;
            padding: 35px;
            background: rgba(255, 255, 255, 0.08);
            backdrop-filter: blur(15px);
            box-shadow: 0 10px 25px rgba(0,0,0,0.3);
            border-radius: 20px;
            text-align: center;
        }}

        .container h1 {{
            font-size: 26px;
            margin-bottom: 12px;
        }}

        .container p {{
            font-size: 14px;
            opacity: 0.85;
            margin-bottom: 20px;
        }}

        img {{
            width: 230px;
            height: 230px;
            margin-bottom: 20px;
            border-radius: 10px;
            box-shadow: 0 0 15px rgba(0,255,255,0.4);
        }}

        a {{
            display: inline-block;
            padding: 12px 20px;
            background: #00d4ff;
            color: black;
            border-radius: 10px;
            text-decoration: none;
            font-weight: 600;
            transition: 0.25s ease-in-out;
        }}

        a:hover {{
            transform: scale(1.05);
            background: #11e0ff;
        }}

        .branding {{
            margin-top: 15px;
            font-size: 12px;
            opacity: 0.7;
            letter-spacing: 1px;
        }}
    </style>
</head>

<body>
    <div class="container">
        <h1>Your QR Code is Ready!</h1>
        <p>URL: {url}</p>

        <img src="/qrcodes/{file_name}" alt="Generated QR Code">

        <br>
        <a href="/">Generate Another</a>

        <div class="branding">Made with ❤️ by Anil</div>
    </div>
</body>
</html>
""")

