import http.server
import socketserver
import socket
import qrcode
import os
import sys
import webbrowser
import threading
import time

PORT = 8000

def get_local_ip():
    try:
        # Connect to an external server to get the local IP used for that connection
        # We don't actually send data
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def generate_qr(url):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img_path = "access_qr.png"
    img.save(img_path)
    return img_path

def start_server():
    Handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Serving at port {PORT}")
        httpd.serve_forever()

if __name__ == "__main__":
    local_ip = get_local_ip()
    url = f"http://{local_ip}:{PORT}/index.html"
    
    print(f"--------------------------------------------------")
    print(f"Server starting...")
    print(f"Local URL: {url}")
    print(f"Generating QR code...")
    
    try:
        qr_path = generate_qr(url)
        print(f"QR code saved to {qr_path}")
        
        # Open the QR code image
        if sys.platform == "win32":
            os.startfile(qr_path)
        else:
            # For other OSs, try generic opener (though this is Windows specific task)
            import subprocess
            subprocess.call(('open', qr_path))
            
    except Exception as e:
        print(f"Error generating/opening QR code: {e}")
        print("Please ensure 'qrcode' and 'pillow' are installed: pip install qrcode[pil]")

    print(f"Scan the QR code with your mobile device to access the mockups.")
    print(f"Press Ctrl+C to stop the server.")
    print(f"--------------------------------------------------")

    # Start server
    start_server()
