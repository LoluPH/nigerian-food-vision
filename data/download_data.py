"""Fetch / stage the project datasets.

Usage (from the repo root):
    python data/download_data.py --mendeley-zip /content/drive/MyDrive/nigerian-food-vision/raw/nigerian_food.zip
    python data/download_data.py --chownet

The Nigerian Food Dataset (Mendeley) has no public direct-download API, so it is downloaded
manually (see data/README.md) and this script only copies and unzips it. CHOWNET is fetched from Zenodo.
"""
import argparse
import shutil
import zipfile
from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent
ZENODO = "https://zenodo.org/api/records/13633554/files/{}/content"
CHOWNET_FILES = ["chownet_multi_label_classification.csv", "About.txt", "chownet_images.zip"]


def download(url: str, dest: Path) -> None:
    if dest.exists():
        print(f"exists, skipping: {dest.name}")
        return
    print(f"downloading {dest.name} ...")
    with requests.get(url, stream=True, timeout=60) as r:
        r.raise_for_status()
        with open(dest, "wb") as f:
            for chunk in r.iter_content(chunk_size=1 << 20):
                f.write(chunk)


def stage_mendeley(zip_path: Path, out_dir: Path) -> None:
    """Copy the zip off Drive to local disk, then unzip (fast I/O for training)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    local_zip = out_dir / zip_path.name
    if not local_zip.exists():
        shutil.copy(zip_path, local_zip)
    with zipfile.ZipFile(local_zip) as z:
        z.extractall(out_dir)
    print(f"unzipped to {out_dir}")


def get_chownet(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for name in CHOWNET_FILES:
        download(ZENODO.format(name), out_dir / name)
    with zipfile.ZipFile(out_dir / "chownet_images.zip") as z:
        z.extractall(out_dir / "images")
    print(f"CHOWNET ready in {out_dir}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--mendeley-zip", type=Path, help="path to the manually downloaded Mendeley zip")
    p.add_argument("--chownet", action="store_true", help="download CHOWNET-V1 from Zenodo")
    p.add_argument("--out", type=Path, default=DATA_DIR)
    a = p.parse_args()
    if a.mendeley_zip:
        stage_mendeley(a.mendeley_zip, a.out / "nigerian_food")
    if a.chownet:
        get_chownet(a.out / "chownet")
