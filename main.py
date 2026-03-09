import qrcode

#taking upi id as input
upi_id = input("Enter your UPI ID: ")

#upi://pay?pa=your_upi_id&pn=Your Name&am=Amount&cu=INR

#defining the payment url based on the upi id and the payment app 
#you can modify these urls based on the payment apps you want to support

phonepe_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234 "
gpay_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234 "
paytm_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234 "


#create Qr codes for each payment app

phonepe_qr = qrcode.make(phonepe_url)
gpay_qr = qrcode.make(gpay_url)
paytm_qr = qrcode.make(paytm_url)

#save the qr codes as images

phonepe_qr.save("phonepe_qr.png")
paytm_qr.save("paytm_qr.png")
gpay_qr.save("gpay_qr.png")



# display the qr codes
phonepe_qr.show()
paytm_qr.show()
gpay_qr.show()
