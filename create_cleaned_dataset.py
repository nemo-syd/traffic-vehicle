from pathlib import Path
from PIL import Image
import hashlib
import shutil

# Original and cleaned dataset paths

dataset_path = Path("dataset")
cleaned_path = Path("dataset_cleaned")

# Prevent overwriting an existing cleaned dataset

if cleaned_path.exists():
    print("Cleaned dataset already exists!")

else:

    train_test_hashes = set()

    # Step 1: Copy train and test

    splits = ["train", "test"]   # Specifying that we want to copy
    # why wedon't write unclean because we want to clean it afterthat copy it 

    for split in splits:

        split_path = dataset_path / split
        output_path = cleaned_path / split

        for class_folder in split_path.iterdir():

            if class_folder.is_dir():

                output_class = output_path / class_folder.name
                output_class.mkdir(parents=True, exist_ok=True)   # mkdir   make directory    parents = True --> if outputpath not exist creates its
                                                                # existok  = True --> if dir already exist Don't show error
                for file in class_folder.iterdir():

                    if file.is_file():

                        image = Image.open(file).convert("RGB")

                        image_data = str(image.size).encode() + image.tobytes()

                        image_hash = hashlib.sha256(image_data).hexdigest()  # return line of number and character

                        train_test_hashes.add(image_hash)

                        shutil.copy2(file, output_class / file.name)   # copy orginal image into directory we created 


    # Step 2: Remove duplicates from unclean

    unclean_path = dataset_path / "unclean"
    output_unclean = cleaned_path / "unclean"

    deleted_count = 0 
    nonrepetitive_count = 0

    for class_folder in unclean_path.iterdir():

        if class_folder.is_dir():

            output_class = output_unclean / class_folder.name
            output_class.mkdir(parents=True, exist_ok=True)

            for file in class_folder.iterdir():

                if file.is_file():

                    image = Image.open(file).convert("RGB")

                    image_data = str(image.size).encode() + image.tobytes()

                    image_hash = hashlib.sha256(image_data).hexdigest()

                    if image_hash in train_test_hashes:

                        deleted_count += 1

                        print("Deleted:", file)

                    else:

                        shutil.copy2(file, output_class / file.name)

                        nonrepetitive_count += 1


    print("\nCleaning completed!")

    print("Excluded images:", deleted_count)
    print("Remaining unclean images:", nonrepetitive_count)