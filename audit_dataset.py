from pathlib import Path

dataset_path = Path("dataset")

splits = ["train", "test", "unclean"]

for split in splits:

    split_path = dataset_path / split

    print("\nSplit:", split)

    total_images = 0

    for class_folder in split_path.iterdir():

        if class_folder.is_dir():

            image_count = 0

            for file in class_folder.iterdir():

                if file.is_file():
                    image_count += 1

            print(class_folder.name, ":", image_count)

            total_images += image_count

    print("Total:", total_images)