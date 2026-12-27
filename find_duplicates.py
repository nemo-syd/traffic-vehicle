from pathlib import Path
from PIL import Image
import hashlib     # library that tool to create hash for our

dataset_path = Path("dataset")

splits = ["train", "test", "unclean"]

image_hashes = {}

for split in splits:

    split_path = dataset_path / split

    for class_folder in split_path.iterdir():

        if class_folder.is_dir():

            for file in class_folder.iterdir():

                if file.is_file():

                    print(file)   # address each image in each folder



                    image = Image.open(file)     #create Hash of image

                    image = image.convert("RGB") #3 channel

                    image_content = image.tobytes()  # extract imagepixcel to binary(bytes)

                    image_hash = hashlib.sha256(image_content).hexdigest()     #create Hash with information of image 



                    image_info = str(file)

                    if image_hash not in image_hashes:
                        image_hashes[image_hash] = []              # if two images have same hash ,path both of them save in one list
                        image_hashes[image_hash].append(image_info)



duplicate_count = 0

for image_hash in image_hashes:                 # if number of path in image hash more than 1 means many image same information

    if len(image_hashes[image_hash]) > 1:

        duplicate_count += 1

        print("\nDuplicate group:")

        for image in image_hashes[image_hash]:
                                print(image)

print("\nTotal duplicate groups:", duplicate_count)