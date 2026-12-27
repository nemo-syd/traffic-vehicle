
from pathlib import Path
from PIL import Image

dataset_path = Path("dataset")

splits = ["train", "test", "unclean"]

for split in splits:

    split_path = dataset_path / split

    print("\nChecking:", split)

    formats = {}

    for class_folder in split_path.iterdir():

        if class_folder.is_dir():

            for file in class_folder.iterdir():

                if file.is_file():

                    image = Image.open(file)

                    image_format = image.format

                    if image_format not in formats:
                        formats[image_format] = 0

                    formats[image_format] += 1

    print("Image formats:")

    for image_format in formats:
        print(image_format, ":", formats[image_format])
