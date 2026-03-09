# 💳 UPI QR Code Generator (Python)

A simple Python project that generates a **UPI payment QR code**.
Anyone can scan the generated QR code using **Google Pay, PhonePe, or Paytm** to make a payment.

This project is useful for **learning Python and creating real-world payment QR codes.**

---

# 🚀 Features

* 📱 Generate UPI payment QR code
* 💳 Works with all UPI apps (GPay, PhonePe, Paytm)
* 🖼 Automatically saves QR code as an image
* 👀 Displays the QR code after generation
* 🧠 Beginner-friendly Python project

---

# 📱 Supported Apps

The generated QR code works with:

* Google Pay
* PhonePe
* Paytm
* Any UPI supported payment app

---

# ⚙ Requirements

Make sure the following are installed:

* 🐍 Python 3.x
* 📦 qrcode library
* 🖼 pillow (image processing)

---

# 📦 Installation

Open terminal and run:

```
pip install qrcode[pil]
```

or

```
python -m pip install qrcode[pil]
```

---

# ▶ How to Run

1️⃣ Clone the repository

```
git clone https://github.com/your-username/upi-qr-generator.git
```

2️⃣ Go into the project folder

```
cd upi-qr-generator
```

3️⃣ Run the Python file

```
python main.py
```

4️⃣ Enter your **UPI ID**

Example:

```
Enter your UPI ID: example@upi
```

---

# 📷 Output

After running the program:

* 🖼 A QR code image will be generated
* 💾 The file will be saved as

```
upi_payment_qr.png
```

* 👀 The QR code will open automatically.

Anyone can scan this QR code to make a **UPI payment**.

---

# 🧾 Example UPI Format

```
upi://pay?pa=upi_id&pn=RecipientName&cu=INR
```

Where:

* `pa` → UPI ID
* `pn` → Recipient Name
* `cu` → Currency (INR)

---

# 📂 Project Structure

```
upi-qr-generator
│
├── main.py
└── README.md
```

---

# 👨‍💻 Author

**Chirag Gupta**

---

If you like this project, please consider giving it a ⭐ on GitHub!
