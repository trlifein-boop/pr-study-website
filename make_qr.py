import sys,qrcode
qrcode.make(sys.argv[1]).save("qr.png");print("qr.png ready")
