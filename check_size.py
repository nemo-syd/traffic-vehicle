
from pathlib import Path
from PIL import Image

dataset_path = Path("dataset")

splits = ["train", "test", "unclean"]

for split in splits:

    split_path = dataset_path / split

    print("\nChecking:", split)

    small_images = 0

    for class_folder in split_path.iterdir():

        if class_folder.is_dir():

            for file in class_folder.iterdir():

                if file.is_file():

                    image = Image.open(file)

                    width, height = image.size

                    if width < 100 or height < 100:    #Approximate boundary

                        small_images += 1

                        print(file, image.size)

    print("Total small images:", small_images)
