from PIL import Image
import sys
import cv2
import numpy as np
import os

def find_available_filename(directory, base_name, start_pole, end_pole, ext):
    """Etsii vapaan tiedostonimen ja lisää numeron, jos nimi on jo käytössä."""
    counter = 1
    new_filepath = os.path.join(directory, f"{base_name}_{start_pole}~{end_pole}{ext}")
    
    while os.path.exists(new_filepath):
        new_filepath = os.path.join(directory, f"{base_name}{counter}_{start_pole}~{end_pole}{ext}")
        counter += 1
    
    return new_filepath
def apply_visibility_filter(image, min_value, max_value, preserve_width=100):
    """
    Peitetään sumennetut alueet harmaalla värillä.
    Säilytetään alue, joka on min_value ja max_value välillä vaakasuunnassa.
    preserve_width määrittää alueen koon, joka ei saa olla sumennettu.
    """
    image = np.array(image)  # Muutetaan kuva numpy-taulukoksi
    
    # Luo maski, joka säilyttää min_value ja max_value välillä olevat arvot vaakasuunnassa
    height, width = image.shape[:2]
    mask = np.zeros_like(image, dtype=bool)
    
    # Määritellään alue, joka on terävä min_value ja max_value välille
    top = min_value
    bottom = top + max_value - min_value
    mask[top:bottom, :] = True  # Säilytetään keskiosa terävänä
    
    # Muutetaan image 3-kanavaiseksi, jos se on 2D (harmaasävyinen kuva)
    if len(image.shape) == 2:
        image_rgb = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
    else:
        image_rgb = image
    
    # Määritellään harmaa väri (esim. keskivihreä sävy)
    gray_color = np.array([128, 128, 128], dtype=np.uint8)
    
    # Korvataan maskin alueella sumennetut osat harmaalla värillä
    result = np.where(mask[..., None], image_rgb, gray_color)  # Käytetään alkuperäistä kuvaa vain maskin alueella
    
    return Image.fromarray(result)  # Palautetaan kuva takaisin PIL-muotoon
def Split_images(lengthM, ImageHeight, ImageViewLength, Original_img, SpitImgSavePath, overlapping, Datalength, StartPole, EndPole, NewImageName, DigitsCount, min_value=50, max_value=200, preserve_width=100):
    """
    Pilkkoo alkuperäisen kuvan ja suodattaa näkyvän alueen min_value ja max_value välille.
    """
    OgImage = Image.open(Original_img).convert("L")  # Muunnetaan harmaasävyksi (GPR-data on yleensä niin)
    NewHeight = ImageHeight

    leveys, ImageHeight = OgImage.size
    ImagePixelRation = leveys / Datalength 
    ImageLengthM = EndPole - StartPole
    PixelOverlap = (512 / ImageViewLength) * overlapping
    ImgCount = Datalength // (ImageViewLength - overlapping)

    if ImgCount == 0:
        ImgCount = 1

    newLength = ImagePixelRation * lengthM
    PoleLength = ImageLengthM // ImgCount
    formatted_decimal_Pole = round(ImageViewLength, 1)

    OverLappingInPole = 0
    if overlapping > 0:
        OverLappingInPole = (512 / ImageViewLength) * overlapping

    ImageName = NewImageName

    for i in range(round(ImgCount)):
        nStarPole = StartPole + (formatted_decimal_Pole - overlapping) * i
       # formatted_StartPole = str(nStarPole).zfill(DigitsCount + 2)
        nEndPole = nStarPole + ImageViewLength
       # formatted_nEndPole = str(nEndPole).zfill(DigitsCount + 2)
        formatted_StartPole = str(int(nStarPole)).zfill(DigitsCount + 2)
        formatted_nEndPole = str(int(nEndPole)).zfill(DigitsCount + 2)

       # Img_Name = f"{SpitImgSavePath}/{ImageName + str(SplitIndex) + '_'}{formatted_StartPole}~{formatted_nEndPole}.png"
    # Create a unique name for each split image
    #    Img_Name = f"{SpitImgSavePath}/{ImageName + '_' }{formatted_StartPole}~{formatted_nEndPole}.png"
        Img_Name = find_available_filename(SpitImgSavePath, NewImageName, formatted_StartPole, formatted_nEndPole, ".png")
        part = OgImage.crop((i * (lengthM - OverLappingInPole), 0, (i + 1) * (lengthM - OverLappingInPole) + OverLappingInPole, ImageHeight))
        part = part.resize((512, NewHeight))

        # **Suoritetaan suodatus näkyvälle alueelle**
        part = apply_visibility_filter(part, min_value, max_value, preserve_width)

        part.save(Img_Name)

        if StartPole + ((i + 1) * (formatted_decimal_Pole - overlapping)) >= EndPole:
            print("Splitting completed successfully")
            break 
if __name__ == "__main__":
    if len(sys.argv) < 12:
        print("Usage: python file.py lengthM ImageHeight ImageViewLength Original_img SplitImgSavePath overlapping DataLength StartPole EndPole NewImageName DigitsCount [min_value max_value]")
        sys.exit(1)

    lengthM = int(sys.argv[1])
    ImageHeight = int(sys.argv[2])
    ImageViewLength = float(sys.argv[3])
    Original_img = sys.argv[4]
    SplitImgSavePath = sys.argv[5]
    overlapping = float(sys.argv[6])
    DataLength = float(sys.argv[7])
    StartPole = float(sys.argv[8])
    EndPole = float(sys.argv[9])
    NewImageName = sys.argv[10]
    DigitsCount = int(sys.argv[11])

    # Tarkistetaan onko min_value ja max_value annettu
    min_value = int(sys.argv[12]) if len(sys.argv) > 12 else 50
    max_value = int(sys.argv[13]) if len(sys.argv) > 13 else 200
   # SplitIndex = int(sys.argv[14])
    # Printataan kaikki arvot
    print("Parsed command-line arguments:")
    print(f"lengthM: {lengthM}")
    print(f"ImageHeight: {ImageHeight}")
    print(f"ImageViewLength: {ImageViewLength}")
    print(f"Original_img: {Original_img}")
    print(f"SplitImgSavePath: {SplitImgSavePath}")
    print(f"overlapping: {overlapping}")
    print(f"DataLength: {DataLength}")
    print(f"StartPole: {StartPole}")
    print(f"EndPole: {EndPole}")
    print(f"NewImageName: {NewImageName}")
    print(f"DigitsCount: {DigitsCount}")
    print(f"min_value: {min_value}")
    print(f"max_value: {max_value}")
  #  print(f"SplitIndex: {SplitIndex}")


    Split_images(lengthM, ImageHeight, ImageViewLength, Original_img, SplitImgSavePath, overlapping, DataLength, StartPole, EndPole, NewImageName, DigitsCount, min_value, max_value)
