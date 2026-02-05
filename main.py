# Import Libraries
import speech_recognition as sr
from reportlab.pdfgen import canvas
from word2number import w2n

# Create recognizer and item storage
r = sr.Recognizer()
items = []

# Define listen function
def listen():
    with sr.Microphone() as source:
        print("🎙 Speak (say 'exit' to finish)")
        audio = r.listen(source)

    try:
        return r.recognize_google(audio).strip()
    except:
        return ""

# Keep listening until user says exit
while True:
    text = listen()

    if not text:
        print("Didn't catch that, try again...")
        continue

    print(f"Recognized Text: {text}")

    if text.lower() == "exit":
        break

    words = text.split()
    price = ""

    # Extract numeric price
    for w in words:
        if w.replace('.', '').isdigit():
            price = w
            break

    # Convert spoken number to digit
    if not price:
        try:
            price = str(w2n.word_to_num(text))
        except:
            price = ""

    # Clean item name
    item_name = " ".join(
        w for w in words
        if not w.replace('.', '').isdigit() and w.lower() != "rs"
    )

    # Store item and price
    if price:
        items.append((item_name, float(price)))
        print(f"Added: {item_name}  Rs.{price}")
    else:
        print("Please repeat. Say item name with price.")

# Generate PDF report
total_amount = sum(price for _, price in items)

c = canvas.Canvas("Items_Report.pdf")
c.setFont("Helvetica-Bold", 16)
c.drawString(200, 800, "Item Report")

c.setFont("Helvetica", 12)
y = 770

for i, (name, price) in enumerate(items, 1):
    c.drawString(50, y, f"{i}. {name} ----------------------- Rs {price:.2f}")
    y -= 20

y -= 30
c.setFont("Helvetica-Bold", 14)
c.drawString(50, y, f"Total Amount: Rs {total_amount:.2f}")

c.save()
print("Report PDF Saved: Items_Report.pdf")