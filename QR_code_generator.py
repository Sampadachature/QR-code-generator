'''
we are going to use python library like qrcode and convert url to qr

'''

import qrcode
url = input("Enter your URL: ")
filename = input("Enter your filename you want to save it as: ")

img = qrcode.make(url)
img.save(f"{filename}.png")