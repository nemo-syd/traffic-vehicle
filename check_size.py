
from pathlib import Path
from PIL import Image
from collections import Counter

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



dataset_path = Path("dataset_cleaned")

image_sizes = []

for split in ["train", "test", "unclean"]:

    split_path = dataset_path / split

    for class_folder in split_path.iterdir():

        if class_folder.is_dir():

            for file in class_folder.iterdir():

                if file.is_file():

                    try:
                        with Image.open(file) as img:
                            image_sizes.append(img.size)

                    except Exception:
                        print("Cannot read:", file)

size_counts = Counter(image_sizes)

total_images = len(image_sizes)

print("Total images:", total_images)
print("Number of different sizes:", len(size_counts))

for size, count in size_counts.most_common():     # Most-common sorts  based on repetition max to min

    percentage = (count / total_images) * 100

    print(f"{size}: {count} images ({percentage:.2f}%)")

