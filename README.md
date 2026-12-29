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

## Notebooks

Each module has a companion notebook in `notebooks/`: detailed explanations, small numeric examples worked by hand and then checked in code, a realistic example on a dataset, and exercises with solutions. Every notebook loads its data from this repository's raw GitHub URL, so it runs top to bottom in a fresh Google Colab (Runtime > Run all). The module pages link to them with an Open in Colab button (added by `js/course-nav.js`).

| # | Notebook |
|---|----------|
| 1 | `notebooks/Module01_Foundations_AI_ML_Python.ipynb` |
| 2 | `notebooks/Module02_Statistics_Sampling.ipynb` |
| 3 | `notebooks/Module03_Linear_Algebra_Regression.ipynb` |
| 4 | `notebooks/Module04_Data_Cleaning_Preprocessing.ipynb` |
| 5 | `notebooks/Module05_Regression.ipynb` |
| 6 | `notebooks/Module06_Classification.ipynb` |
| 7 | `notebooks/Module07_Clustering.ipynb` |
| 8 | `notebooks/Module08_Feature_Selection.ipynb` |
| 9 | `notebooks/Module09_Feature_Engineering.ipynb` |
| 10 | `notebooks/Module10_Dimensionality_Reduction.ipynb` |
| 11 | `notebooks/Module11_Simple_Neural_Network.ipynb` |
| 12 | `notebooks/Module12_PyTorch.ipynb` |
| 13 | `notebooks/Module13_NLP_Text_Preprocessing.ipynb` |
| 14 | `notebooks/Module14_NLP_Classification_Topics_Embeddings.ipynb` |
| — | `notebooks/Final_Project_RF_XGBoost_Starter.ipynb` (starter scaffold, not a solution) |

## Datasets

- `housing_sample_dataset.csv`: practice data for regression (Modules 2 and 5).
- `movie_reviews.csv`: Modules 13 and 14. Movie Review Polarity dataset v2.0 (Bo Pang and Lillian Lee, Cornell), as distributed with NLTK; 2,000 reviews, columns `review_id`, `review`, `sentiment` (1,000 positive, 1,000 negative). Also available as `nltk.corpus.movie_reviews`.
- `breast_cancer_wisconsin.csv`: final project data. Breast Cancer Wisconsin (Diagnostic), UCI Machine Learning Repository; 569 patients, 30 features, target `diagnosis` (Malignant/Benign). Also available as `sklearn.datasets.load_breast_cancer()`.
- `data/m02_ab_test_ecommerce.csv`: synthetic A/B test data for Module 2 (10,000 users).
- `data/m04_messy_customers.csv`: synthetic customer data with deliberate problems (missing values, duplicates, inconsistent text, bad dates, outliers) for Module 4.
- `data/m07_customers.csv`: synthetic customer segmentation data for Module 7 (420 customers).
- `data/m09_trips.csv`: synthetic Raleigh, NC ride trips with timestamps and coordinates for Module 9 (1,500 trips).

The files in `data/` are synthetic and generated with a fixed seed; each notebook's appendix shows the code that made them.

## Navigation

`js/course-nav.js` (styles in `css/course.css`) adds to every page a fixed top bar with a **Menu** button that opens the course menu (all modules, Module 2's sections, the current page highlighted), the student's progress bar, and previous/next links. To add, rename or reorder a module, edit the `MODULES` list in that file and the module list in `index.html`.

### Progress and knowledge checks

- Each page has a **Mark as complete** button. A module's progress is half its page(s) marked complete and half its knowledge-check questions answered correctly; the course total is the average over the 15 modules. The bar shows in the top bar, the menu and on the home page.
- Progress is saved only in the student's browser (`localStorage`, key `iaf604-progress-v1`). Nothing is sent to a server, it does not follow the student to another device or browser, and the menu and home page have a Reset button.
- The knowledge-check questions (multiple choice and numeric, with instant feedback and an explanation) are in `js/quiz-bank.js`, one list per module (`m01` to `m14`). Edit that file to change them; the format is described at its top. Then run `python tools/build_nav.py`, which writes a plain-HTML copy of the menu and the questions (with Show answer boxes) into each page, so they also show before or without JavaScript; the script replaces those copies with the interactive versions. Modules 8, 9, 10, 13 and 14 also keep their own quizzes inside the page.
