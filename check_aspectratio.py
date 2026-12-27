
from pathlib import Path
from PIL import Image

dataset_path = Path("dataset")

splits = ["train", "test", "unclean"]

for split in splits:

    split_path = dataset_path / split

    print("\nChecking:", split)

    unusual_images = 0

    for class_folder in split_path.iterdir():

        if class_folder.is_dir():

            for file in class_folder.iterdir():

                if file.is_file():

                    image = Image.open(file)

                    width, height = image.size

                    aspect_ratio = width / height

                    if aspect_ratio < 0.5 or aspect_ratio > 2:

                        unusual_images += 1

                        print("Image:", file)
                        print("Size:", image.size)
                        print("Aspect Ratio:", aspect_ratio)

    print("Total unusual images:", unusual_images)
