from pathlib import Path
from PIL import Image

# dataset_path = Path("dataset")

# splits = ["train", "test", "unclean"]

# for split in splits:

#     split_path = dataset_path / split

#     print("\nChecking:", split)

#     healthy_images = 0
#     corrupted_images = 0

#     for class_folder in split_path.iterdir():

#         if class_folder.is_dir():

#             for file in class_folder.iterdir():

#                 if file.is_file():

#                     try:
#                         image = Image.open(file)
#                         image.verify()     #check structe image untill it broken or not 

#                         healthy_images += 1

#                     except:
#                         corrupted_images += 1
#                         print("Corrupted:", file)

#     print("Healthy images:", healthy_images)
#     print("Corrupted images:", corrupted_images)


dataset_path = Path("dataset")

splits = ["train", "test", "unclean"]

for split in splits:

    split_path = dataset_path / split

    print("\nChecking dimensions:", split)

    for class_folder in split_path.iterdir():

        if class_folder.is_dir():

            print("\nClass:", class_folder.name)

            for file in class_folder.iterdir():

                if file.is_file():

                    try:
                        image = Image.open(file)

                        width, height = image.size

                        print(file.name, ":", width, "x", height)

                    except:
                        pass
                  
