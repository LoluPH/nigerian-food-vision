# Data

No images are stored in this repository. Both datasets are CC BY 4.0 and are downloaded separately.

## 1. Nigerian Food Dataset (training / validation / test)

- **Source:** Osadebey, T., Oyefusi, S., & Udeogu, M. (2024). *Nigerian Food Dataset* (Version 2) [Data set]. Mendeley Data. https://doi.org/10.17632/2vktdxfxv7.2
- **Page:** https://data.mendeley.com/datasets/2vktdxfxv7/2
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Contents:** 10 Nigerian dishes, images scraped from Bing Images, provided as `train/` and `test/` folders.

**How to get it**

1. Open the Mendeley page above and click **Download All** (a zip file).
2. Upload the zip to Google Drive under `MyDrive/nigerian-food-vision/raw/nigerian_food.zip`.
3. Run the notebook. Its setup cell copies the zip to the Colab VM's local disk (`/content`) and unzips it there, because reading thousands of small files directly from Drive makes training very slow.

**Changes made:** we merge the original train/test folders, remove exact and near-duplicate images, and re-split them into train/validation/test (stratified, fixed seed). See the notebook's EDA section.

## 2. CHOWNET-V1 (external test set)

- **Source:** AI Saturdays Lagos, Afonja, T., & Igwegbe, G. (2024). *CHOWNET: An Image Dataset of Nigerian Food* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.13633554
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Contents:** 118 photos with 99 multi-label annotations (CSV / COCO / YOLO).

**How to get it:** `python data/download_data.py --chownet` (or the notebook calls it). The script downloads only the multi-label CSV, `About.txt` and the image zip.

**Changes made:** we keep only images whose labels contain exactly one of our 10 classes, so we can test the single-label classifier on them. A few mixed-plate images are shown separately as an example of the model's limits.
