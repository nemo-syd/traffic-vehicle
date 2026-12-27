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

                    image_data = str(image.size).encode() + image.tobytes()  # extract imagepixcel to binary(bytes) and we want same size same information

                    image_hash = hashlib.sha256(image_data).hexdigest()     #create Hash with information of image 



                    image_info = str(file)

                    if image_hash not in image_hashes:
                        image_hashes[image_hash] = []              # if two images have same hash ,path both of them save in one list
                    image_hashes[image_hash].append(image_info)



duplicate_count = 0
 
  # Find duplicate groups

duplicate_count = 0

conflict_count = 0     #same image different class(label)

for image_hash in image_hashes:

    if len(image_hashes[image_hash]) > 1:                   # if number of path in image hash more than 1 means many image same information

        duplicate_count += 1

        print("\nDuplicate group:")

        labels = []

        for image_path in image_hashes[image_hash]:

            print(image_path)

            image_class = Path(image_path).parent.name   #return folder that file exist in name its folder

            if image_class not in labels:
                labels.append(image_class)

        if len(labels) > 1:

            conflict_count += 1

            print("LABEL CONFLICT:", labels)


print("\nTotal duplicate groups:", duplicate_count)

print("Total label conflicts:", conflict_count)
