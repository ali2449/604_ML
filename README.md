# IAF 604: Machine Learning & Predictive Analytics

Course site for IAF 604 at UNC Greensboro (instructor: Ali Noori), published with GitHub Pages:
https://ali2449.github.io/604_ML/

## Modules

| # | Topic | Page |
|---|-------|------|
| 1 | Foundations: AI, ML, Tools, Python & Cloud | `Module1.html` |
| 2 | Statistics & Sampling for ML (8 sections) | `Module3.html`, `Module3_section1-8.html` |
| 3 | Linear Algebra & Linear Regression | `LR.html` |
| 4 | Data Cleaning & Preprocessing | `Module4.html` |
| 5 | Supervised Learning: Regression | `Module5.html` |
| 6 | Supervised Learning: Classification | `Module6.html` |
| 7 | Unsupervised Learning: Clustering | `Module7.html` |
| 8 | Feature Selection | `Module8.html` |
| 9 | Feature Engineering | `Module12.html` |
| 10 | Dimensionality Reduction | `Module9.html` |
| 11 | Simple Neural Network | `Module10.html` |
| 12 | PyTorch: Regression to Neural Networks | `PyTorch.html` |
| 13 | Classic NLP I: Text Preprocessing & Representation | `NLP1.html` |
| 14 | Classic NLP II: Classification, Topics & Embeddings | `NLP2.html` |
| — | Final Project: Random Forest & XGBoost | `Project01.html` |

File names are kept from earlier terms so existing links keep working; the module numbers students see come from the page titles, the course home (`index.html`) and `js/course-nav.js`.

## Running the code

Use Google Colab, or locally:

```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Module 12 needs PyTorch; install it from pytorch.org for your machine (Colab already has it). The optional autoencoder example in Module 10 uses TensorFlow. The word2vec example in Module 14 uses gensim (`pip install gensim`).

## Datasets

- `housing_sample_dataset.csv`: practice data for regression (Modules 2 and 5).
- `movie_reviews.csv`: Modules 13 and 14. Movie Review Polarity dataset v2.0 (Bo Pang and Lillian Lee, Cornell), as distributed with NLTK; 2,000 reviews, columns `review_id`, `review`, `sentiment` (1,000 positive, 1,000 negative). Also available as `nltk.corpus.movie_reviews`.
- `breast_cancer_wisconsin.csv`: final project data. Breast Cancer Wisconsin (Diagnostic), UCI Machine Learning Repository; 569 patients, 30 features, target `diagnosis` (Malignant/Benign). Also available as `sklearn.datasets.load_breast_cancer()`.

## Navigation

`js/course-nav.js` adds the top bar and previous/next links to every page. To add, rename or reorder a module, edit the `MODULES` list in that file and the module list in `index.html`.
