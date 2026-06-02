from PIL import Image
from decimal import Decimal
import sys

def Split_images(lengthM, ImageHeight, ImageViewLength, Original_img, SpitImgSavePath, overlapping, Datalength, StartPole , EndPole, NewImageName, DigitsCount):
    # Open the original image
    OgImage = Image.open(Original_img)
    NewHeight = ImageHeight

    # Get the width and height of the original image
    leveys, ImageHeight = OgImage.size
    
    # Calculate the ratio of image pixels to data length
    ImagePixelRation = leveys / Datalength 

    # Calculate the length of the image data
    ImageLengthM = EndPole - StartPole
    
    # Calculate the pixel overlap based on the ImageViewLength
    PixelOverlap = (512 / ImageViewLength) * overlapping
    
    # Calculate the number of images to be split
    ImgCount = Datalength // (ImageViewLength - overlapping)

    if ImgCount == 0:
        ImgCount = 1
    
    # Calculate the new length based on the ratio
    newLength = ImagePixelRation * lengthM
    
    # Calculate the length of each pole
    PoleLength = ImageLengthM // ImgCount
    
    # Round ImageViewLength to one decimal place
    formatted_decimal_Pole = round(ImageViewLength, 1)

    # Print information for debugging
    print(f"DataStartPole {StartPole}")
    print(f"EndPole {EndPole}")
    print(f"Image length {leveys}")
    print(f"Datalength {Datalength}")
    print(f"ImagePixelRation {ImagePixelRation}")
    print(f"PixelOverlap {PixelOverlap}")
    print(f"ImageCount {ImgCount}")
    print(f"DigitsCount {DigitsCount}")
    print(f"NewLength when ImagePixelRation * lengthM {newLength}")
    print(f"PoleLength {PoleLength}")
    print(f"formatted_Pole = {formatted_decimal_Pole}")
    print(f"ImageViewLength = {ImageViewLength}")

    OverLappingInPole = 0
    
    # If there's overlapping, calculate the overlap in each pole
    if overlapping > 0:
        print(f"Overlapping = {overlapping}")
        OverLappingInPole = (512 / ImageViewLength) * overlapping
        print(OverLappingInPole)

    ImageName = NewImageName
    print(ImgCount)

    # Loop through the number of images to be split
    for i in range(round(ImgCount)):
        nStarPole = StartPole +  (formatted_decimal_Pole - overlapping) * i

        # Format start pole value with leading zeros
        formatted_StartPole = str(nStarPole).zfill(DigitsCount +2)

        nEndPole = nStarPole + ImageViewLength

        # Format end pole value with leading zeros
        formatted_nEndPole = str(nEndPole).zfill(DigitsCount + 2) 

        print(f"Split image {i + 1} = {i + 1, formatted_StartPole} - {formatted_nEndPole}")

        # Create a unique name for each split image
        Img_Name = f"{SpitImgSavePath}/{ImageName + '_' }{formatted_StartPole}~{formatted_nEndPole}.png"
        
        # Crop, resize, and save the split image
        part = OgImage.crop((i * (length - OverLappingInPole), 0, (i + 1) * (length - OverLappingInPole) + OverLappingInPole, ImageHeight))
        part = part.resize((512, NewHeight))
        part.save(Img_Name)

        # Check if the end pole of the current split image exceeds the specified EndPole
        if  StartPole + ((i + 1) * (formatted_decimal_Pole - overlapping)) >= EndPole:
            print("Splitting completed successfully")
            break 

if __name__ == "__main__":
    # Check if the correct number of command-line arguments are provided
    if len(sys.argv) != 12:
        print("Usage: python file.py length, ImageHeight,ImageViewLength, Original_img, SpitImgSavePath, overlapping, Datalength, StartPole, EndPole, NewImageName, DigitsCount")
        sys.exit(1)
        
    print("Command-line arguments:", sys.argv)
    # Parse command-line arguments
    length = int(sys.argv[1])
    ImageHeight = int(sys.argv[2])
    ImageViewLength = int(sys.argv[3])
    Original_img = sys.argv[4]
    SpitImgSavePath = sys.argv[5]
    overlapping = int(sys.argv[6])
    Datalength = Decimal(sys.argv[7])
    StartPole = Decimal(sys.argv[8])
    EndPole = Decimal(sys.argv[9])
    NewImageName = sys.argv[10]
    DigitsCount = int(sys.argv[11])

        # Print the parsed values for debugging
    print("Parsed command-line arguments:")
    print(f"length: {length}")
    print(f"ImageHeight: {ImageHeight}")
    print(f"ImageViewLength: {ImageViewLength}")
    print(f"Original_img: {Original_img}")
    print(f"SpitImgSavePath: {SpitImgSavePath}")
    print(f"overlapping: {overlapping}")
    print(f"Datalength: {Datalength}")
    print(f"StartPole: {StartPole}")
    print(f"EndPole: {EndPole}")
    print(f"NewImageName: {NewImageName}")
    print(f"DigitsCount: {DigitsCount}")

    # Call the Split_images function with the parsed arguments
    Split_images(length, ImageHeight,ImageViewLength, Original_img, SpitImgSavePath, overlapping, Datalength, StartPole, EndPole, NewImageName, DigitsCount)