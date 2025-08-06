import os
import re
import pytesseract
from pdf2image import convert_from_path
import json
from PIL import Image

# Converting the pdf into an image
def extract_text_from_pdf(pdf_path):
    text = ""
    pages = convert_from_path(pdf_file)
    for page in pages:
        text += pytesseract.image_to_string(page)
    return text

# Extracting information from the pdf
def parse_invoice(text):
    data = {}
    try:
        data['invoice_number'] = re.search('Invoice\s')
    except:
        data['invoice_number'] = None

    try:
        data['date'] = re.search('Date:')
    except:
        data['date'] = None

    try:
        data['subtotal'] = float(re.search('Subtotal'))
    except:
        data['subtotal'] = 0.0

    try:
        data['tax'] = float(re.search('Tax'))
    except:
        data['tax'] = 0.0

    try:
        data['total'] = float(re.search('Total'))
    except:
        data['total'] = 0.0
    
    if round(data['subtotal'] + data['tax'], 2) != data['total']:
        data['validation'] = "Error: Sum does not match total"
    else:
        data['validation'] = "OK"
    
    return data

#Saving as json
def save_to_json(data, output_file):
    with open(output_file, "w") as f:
        json.dump(data, f, indent=4)


if __name__ == "__main__":
    pdf_path = "invoice.pdf" #Will be replaced with the name of the actual pdf until updated to read from input
    text = extract_text_from_pdf(pdf_path)
    invoice_data = parse_invoice(text)
    save_to_json(invoice_data, "invoice.json")
    print("Saved extracted data as JSON")
