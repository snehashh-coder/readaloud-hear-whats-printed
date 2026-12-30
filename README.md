## Inspiration
Have you tried reading the expiry date on a medicine strip? The print is so small. For elderly people or someone with weak eyesight, it's even harder. I want them to be able to just hear it.

## What it does
You take a photo of a medicine strip, bill or notice. ReadAloud shows the text and reads it out. Things like dose, expiry date and amount to pay come first.

## How I'm building it
I'm using Python and Streamlit for the app. EasyOCR reads the text from the photo and gTTS turns it into voice. Pillow and NumPy handle the image.

## Challenges I expect
Blurry photos, bad light, curved strips and very small letters.

## What I want to learn
How to join text reading and voice in one app that anyone can use without help.

## What's next
I want to test it with real people, add Odia and make the voice work offline.
## How to run
```
pip install -r requirements.txt
streamlit run app.py
```
