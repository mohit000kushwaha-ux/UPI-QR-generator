import qrcode
print("QR Code library is ready!")


# Taking UPI ID as a input
upi_id = input(" Enter your UPI ID = ")

#upi://pay?pa=UPI_ID&pn=NAME&am=Account&cu=CURRENCY&tn=MESSAGE


#Deffination the payment URL based on the UPI ID and the payment app
#You can modify these URLs based on the payment apps you wnt to support

phonepe_url = f'upi://?pa={upi_id}&pn=Racipient%20Name&mc=1234'
paytm_url = f'upi://?pa={upi_id}&pn=Racipient%20Name&mc=1234'
google_pay_url = f'upi://?pa={upi_id}&pn=Racipient%20Name&mc=1234'

#Create QR Codes for each payment app
phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(phonepe_url)
google_pay_qr = qrcode.make(phonepe_url)

#Save the QR code to image file (optional)
phonepe_qr.save('phonepe_qr.png')
paytm_qr.save('phonepe_qr.png')
google_pay_qr.save('phonepe_qr.png')
