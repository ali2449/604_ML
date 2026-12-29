# IAF 604: Machine Learning & Predictive Analytics

Course site for IAF 604 at UNC Greensboro (instructor: Ali Noori), published with GitHub Pages:
https://ali2449.github.io/604_ML/

## Modules

The course runs about 15 weeks: 14 modules and a final project. Four modules have two parts (A and B), one page each.

| # | Topic | Page |
|---|-------|------|
| 1 | Foundations: AI, ML, problem framing, reproducible work, Python & Cloud | `Module1.html` |
| 2 | Statistics & Sampling for ML (8 sections) | `Module3.html`, `Module3_section1-8.html` |
| 3 | Linear Algebra & Linear Regression | `LR.html` |
| 4 | Data Wrangling: SQL, Cleaning & Preprocessing | `Module4.html` |
| 5 | Supervised Learning: Regression | `Module5.html` |
| 6 | Supervised Learning: Classification | `Module6.html` |
| 7 | Model Evaluation, Validation & Tuning (new) | `Evaluation.html` |
| 8A | Feature Engineering | `Module12.html` |
| 8B | Feature Selection | `Module8.html` |
| 9 | Interpretability, Fairness & Responsible AI (new) | `ResponsibleAI.html` |
| 10A | Unsupervised Learning: Clustering | `Module7.html` |
| 10B | Dimensionality Reduction | `Module9.html` |
| 11 | Time Series & Forecasting (new) | `TimeSeries.html` |
| 12A | Simple Neural Network | `Module10.html` |
| 12B | PyTorch: Regression to Neural Networks | `PyTorch.html` |
| 13A | Classic NLP I: Text Preprocessing & Representation | `NLP1.html` |
| 13B | Classic NLP II: Classification, Topics & Embeddings | `NLP2.html` |
| 14 | Deployment, MLOps & Communicating Results (new) | `MLOps.html` |
| — | Final Project: Random Forest & XGBoost, ready for real use | `Project01.html` |

`course-map.html` has the week-by-week plan and what changed in the December 2026 rework, and why.
File names of older pages are kept so existing links keep working; the module numbers students see come from the page titles, the course home (`index.html`) and `js/course-nav.js`.

## Slide lessons

`s_index.html` lists an interactive slide lesson for every module (`s_module1.html` ... `s_module14.html`, with `s_module8a.html` / `s_module8b.html` and so on for two-part modules). Each has runnable Python cells, narration in the browser's built-in voice, captions, practice and a self-check. They share `css/slides.css`, `js/slides.js`, `js/slides-widgets.js` (quizzes, games and interactive diagrams) and the Python Lab worker `js/pylab-worker.js`. Most code cells in Modules 2 to 14 are the Python Lab samples from `labs/src/`; if you change a sample there, update the matching slide too.

## Running the code

Use Google Colab, or locally:

```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Module 12B needs PyTorch; install it from pytorch.org for your machine (Colab already has it). The optional autoencoder example in Module 10B uses TensorFlow. The word2vec example in Module 13B uses gensim (`pip install gensim`). Module 9 uses SHAP (`pip install shap`).

## Notebooks

Each module has a companion notebook in `notebooks/`: detailed explanations, small numeric examples worked by hand and then checked in code, a realistic example on a dataset, and exercises with solutions. Every notebook loads its data from this repository's raw GitHub URL, so it runs top to bottom in a fresh Google Colab (Runtime > Run all). The module pages link to them with an Open in Colab button (added by `js/course-nav.js`).

| # | Notebook |
|---|----------|
| 1 | `notebooks/Module01_Foundations_AI_ML_Python.ipynb` |
| 2 | `notebooks/Module02_Statistics_Sampling.ipynb` |
| 3 | `notebooks/Module03_Linear_Algebra_Regression.ipynb` |
| 4 | `notebooks/Module04_SQL_for_Analytics.ipynb`, `notebooks/Module04_Data_Cleaning_Preprocessing.ipynb` |
| 5 | `notebooks/Module05_Regression.ipynb` |
| 6 | `notebooks/Module06_Classification.ipynb` |
| 7 | `notebooks/Module07_Model_Evaluation_Tuning.ipynb` |
| 8A | `notebooks/Module08A_Feature_Engineering.ipynb` |
| 8B | `notebooks/Module08B_Feature_Selection.ipynb` |
| 9 | `notebooks/Module09_Interpretability_Fairness.ipynb` |
| 10A | `notebooks/Module10A_Clustering.ipynb` |
| 10B | `notebooks/Module10B_Dimensionality_Reduction.ipynb` |
| 11 | `notebooks/Module11_Time_Series_Forecasting.ipynb` |
| 12A | `notebooks/Module12A_Simple_Neural_Network.ipynb` |
| 12B | `notebooks/Module12B_PyTorch.ipynb` |
| 13A | `notebooks/Module13A_NLP_Text_Preprocessing.ipynb` |
| 13B | `notebooks/Module13B_NLP_Classification_Topics_Embeddings.ipynb` |
| 14 | `notebooks/Module14_Deployment_MLOps_Communication.ipynb` |
| — | `notebooks/Final_Project_RF_XGBoost_Starter.ipynb` (starter scaffold, not a solution) |

Assignment notebooks are in `assignments/` (`Module01_Assignment.ipynb` ... `Module14_Assignment.ipynb`, with `Module08A_Assignment.ipynb` / `Module08B_Assignment.ipynb` and so on for two-part modules). Students submit every assignment and the project on Canvas.

## Datasets

- `housing_sample_dataset.csv`: practice data for regression (Modules 2 and 5).
- `movie_reviews.csv`: Modules 13A and 13B. Movie Review Polarity dataset v2.0 (Bo Pang and Lillian Lee, Cornell), as distributed with NLTK; 2,000 reviews, columns `review_id`, `review`, `sentiment` (1,000 positive, 1,000 negative). Also available as `nltk.corpus.movie_reviews`.
- `breast_cancer_wisconsin.csv`: final project data. Breast Cancer Wisconsin (Diagnostic), UCI Machine Learning Repository; 569 patients, 30 features, target `diagnosis` (Malignant/Benign). Also available as `sklearn.datasets.load_breast_cancer()`.
- `data/m02_ab_test_ecommerce.csv`: synthetic A/B test data for Module 2 (10,000 users).
- `data/m04_messy_customers.csv`: synthetic customer data with deliberate problems (missing values, duplicates, inconsistent text, bad dates, outliers) for Module 4.
- `data/m07_customers.csv`: synthetic customer segmentation data for Module 10A (420 customers).
- `data/m09_trips.csv`: synthetic Raleigh, NC ride trips with timestamps and coordinates for Module 8A (1,500 trips).
- `data/ehr_patients.csv`, `data/ehr_encounters.csv`, `data/ehr_labs.csv`: synthetic electronic health record tables (2,600 patients, 13,609 encounters, 60,865 lab results) for the SQL lessons in Module 4.
- `data/readmissions.csv`: synthetic 30-day readmission table (13,170 discharges, 16% readmitted) used in Modules 7, 9 and 14. It has realistic problems built in: values missing more often for some payers, a lab whose units change at one campus in July 2025 (data drift), and a clinic that lowers heart-failure readmissions from April 2025 (concept drift).
- `data/ed_daily_visits.csv`: synthetic daily emergency department visits, 2021 to 2025, with weekly and yearly patterns, flu seasons and holidays, for Module 11.

The files in `data/` are synthetic and generated with a fixed seed (no real patients). The health files come from `tools/make_health_data.py` (`python tools/make_health_data.py` rebuilds them); the others are made in their notebook's appendix.

## Navigation

`js/course-nav.js` (styles in `css/course.css`) adds to every page a fixed top bar with a **Menu** button that opens the course menu (all modules, Module 2's sections, the current page highlighted), the student's progress bar, and previous/next links. To add, rename or reorder a module, edit the `MODULES` list in that file and the module list in `index.html`.

### Progress and knowledge checks

- Each page has a **Mark as complete** button. A page's progress is half for marking it complete and half for its knowledge-check questions answered correctly; a two-part module averages its two pages, and the course total is the average over the 15 modules (14 plus the final project). The bar shows in the top bar, the menu and on the home page.
- Progress is saved only in the student's browser (`localStorage`, key `iaf604-progress-v1`). Nothing is sent to a server, it does not follow the student to another device or browser, and the menu and home page have a Reset button.
- The knowledge-check questions (multiple choice and numeric, with instant feedback and an explanation) are in `js/quiz-bank.js`, one list per page (`m01` to `m14`, with `m08a`/`m08b`, `m10a`/`m10b`, `m12a`/`m12b` and `m13a`/`m13b` for two-part modules). Edit that file to change them; the format is described at its top. Then run `python tools/build_nav.py`, which writes a plain-HTML copy of the menu and the questions (with Show answer boxes) into each page, so they also show before or without JavaScript; the script replaces those copies with the interactive versions. Modules 8A, 8B, 10B, 13A and 13B also keep their own quizzes inside the page.

## Python Lab, assignments and the self-test

- Every module page has a **Python Lab**: a browser editor that runs Python with Pyodide (no install). Its samples live in `labs/src/<key>/*.py` (keys `m01` ... `m14`, `m08a`, `m15` and so on).
- Assignment specs live in `assignments/src/<key>.py`.
- `python tools/build_labs.py [keys]` builds `labs/<key>.json`, the assignment notebooks in `assignments/` and the lab and assignment blocks in each page. `python tools/test_labs.py [keys]` runs every lab sample with local Python.
- `labs/selftest.html` runs every sample in the browser and checks that each page loads its editor (`?m=m07,m14` picks pages, `&slow=1` adds the slow samples).
