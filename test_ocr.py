import pytesseract
import cv2

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

img = cv2.imread("sample.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Decide processing type
if gray.std() > 50:
    print("Using SIMPLE pipeline")
    
    _, processed = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

else:
    print("Using ADVANCED pipeline")
    
    blur = cv2.GaussianBlur(gray, (3, 3), 0)
    _, processed = cv2.threshold(
        blur, 0, 255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

# Save debug image
cv2.imwrite("processed.png", processed)

# OCR
custom_config = r'--oem 3 --psm 6'
text = pytesseract.image_to_string(processed, config=custom_config)

print("Extracted Text:")
print(text)