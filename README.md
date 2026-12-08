# Nigerian Food Vision

Image classification of 10 Nigerian dishes, framed as a **responsible-AI study of representation bias**: what does an ImageNet-trained model "see" when shown West African food, and how much does a small, culturally specific dataset change that?

> Individual project for MGSC 673 (AI & Deep Learning), McGill MMA. Work in progress.

## Approach

| # | Model | Purpose |
|---|-------|---------|
| 1 | ImageNet ResNet-18, no training | Bias exhibit: which ImageNet labels does it give Nigerian dishes? |
| 2 | Small CNN from scratch | Baseline |
| 3 | ResNet-18 feature extraction (frozen backbone, new head) | Transfer learning |
| 4 | ResNet-18 fine-tuning (last block unfrozen, lower LR) | Transfer learning |
| 5 | Data augmentation on vs off | Controlled experiment |

Evaluation covers learning curves, a confusion matrix, per-class accuracy, a gallery of wrong predictions, Grad-CAM, and an external test on CHOWNET-V1.

## Repository layout

```
notebooks/   main notebook (runs top to bottom in Google Colab)
data/        download script + attribution only (no images committed)
results/     experiment_log.csv, training histories, plots
```

Model weights are stored on Google Drive, not in git.

## Reproduce

1. Get the data: see [`data/README.md`](data/README.md).
2. Open `notebooks/` in Google Colab with a GPU runtime, then **Runtime → Run all**.

## Data & licenses

- Nigerian Food Dataset, Osadebey, Oyefusi & Udeogu (2024), Mendeley Data, [doi:10.17632/2vktdxfxv7.2](https://doi.org/10.17632/2vktdxfxv7.2), CC BY 4.0
- CHOWNET-V1, AI Saturdays Lagos, Afonja & Igwegbe (2024), Zenodo, [doi:10.5281/zenodo.13633554](https://doi.org/10.5281/zenodo.13633554), CC BY 4.0
