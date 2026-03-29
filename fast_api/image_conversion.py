from pdf2image import convert_from_bytes 

def convert_to_image(byteinp) :
  images = convert_from_bytes(byteinp)
  return images 