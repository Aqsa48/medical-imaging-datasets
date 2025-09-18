# Medical Imaging Datasets Repository (Starter)

This repository is a starter template for organizing and working with medical imaging datasets.
It includes:
- dataset folder with a tiny sample image set and annotations
- preprocessing scripts
- utility loaders and visualization helpers
- a small baseline example
- documentation and a sample notebook

## Quick start

```
git clone <your-repo-url>
cd medical-imaging-datasets
python -m venv .venv
source .venv/bin/activate   # Linux / macOS
.\.venv\Scripts\activate # Windows (PowerShell)
pip install -r requirements.txt
```

To explore the sample dataset (a few tiny PNGs):
```
python -c "from utils.data_loader import load_images_from_folder; import numpy as np; imgs = load_images_from_folder('datasets/sample_dataset/images/Train'); print('Loaded', len(imgs), 'images')"
```

## Structure
- `datasets/` → Raw datasets (images + annotations)
- `preprocessing/` → Scripts for cleaning and preparing data
- `notebooks/` → Jupyter notebooks for exploration
- `utils/` → Helper scripts (loaders, augmentation, visualization)
- `benchmarks/` → Baseline models and results
- `docs/` → Documentation

## License
MIT License
