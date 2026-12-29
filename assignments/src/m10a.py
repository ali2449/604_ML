SPEC = dict(
    num=10,
    part="A",
    file="Module7.html",
    nb_name="Module10A_Assignment.ipynb",
    title="Customer Segmentation with Clustering",
    points=100,
    est_time="4 to 5 hours",
    datasets=[("data/m07_customers.csv",
               "420 synthetic retail customers: age, annual income ($k), spending score (1 to 100), visits per month and share of purchases made online. No labels.")],
    overview="The marketing team wants customer segments it can target with different campaigns. There is no right answer to look up, "
             "so you will compare clustering methods with internal metrics and judgment, then turn the clusters into personas the team can use.",
    objectives=[
        "Prepare data for distance-based clustering and explain why scaling matters.",
        "Choose the number of clusters with the elbow method and silhouette analysis.",
        "Apply k-means, hierarchical clustering and DBSCAN, and compare them with internal metrics.",
        "Translate clusters into actionable business personas and check their stability.",
    ],
    setup_code='''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering, DBSCAN
from sklearn.neighbors import NearestNeighbors
from sklearn.metrics import silhouette_score, silhouette_samples, davies_bouldin_score, calinski_harabasz_score, adjusted_rand_score
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m07_customers.csv")
features = ["age", "annual_income_k", "spending_score", "visits_per_month", "online_share"]
print(df.shape)
df.head()''',
    tasks=[
        dict(title="Explore and scale", points=15,
             text="Look before you cluster.",
             items=["Show summary statistics and a scatter-plot matrix (or pairwise scatter plots) of the five features.",
                    "Standardize the features into <code>X</code>.",
                    "Run k-means (k = 4) on raw and on standardized features and report how many customers change cluster (use the adjusted Rand index)."],
             code='''# 1.1 Summary and pairwise plots
# TODO: pd.plotting.scatter_matrix(df[features], figsize=(9, 9))

# 1.2 Standardize
X = None  # TODO

# 1.3 Raw vs scaled k-means
# TODO''',
             questions=["Which feature dominates the raw distances, and why does that make unscaled clustering misleading?"]),
        dict(title="Choose k for k-means", points=20,
             text="Use evidence, not a guess.",
             items=["For k = 2 to 10, record inertia and silhouette score and plot both.",
                    "For your two best candidate values of k, draw a silhouette plot (silhouette value of each customer, grouped by cluster).",
                    "Choose k and fit the final k-means model."],
             code='''# 2.1 Elbow and silhouette for k = 2..10
# TODO

# 2.2 Silhouette plots for two candidate k values
# TODO: silhouette_samples(X, labels)

# 2.3 Final k-means
best_k = None  # TODO
kmeans_labels = None  # TODO''',
             questions=["Explain your choice of k using both plots. Did the elbow and the silhouette agree?"]),
        dict(title="Hierarchical clustering and DBSCAN", points=25,
             text="Try two other families of algorithms.",
             items=["Build a Ward-linkage dendrogram and cut it into the same number of clusters as your k-means.",
                    "Compare the hierarchical and k-means labels with the adjusted Rand index.",
                    "For DBSCAN, use a k-distance plot (5th nearest neighbor) to pick <code>eps</code>, then fit DBSCAN and report clusters and noise points.",
                    "Make one table of silhouette, Davies-Bouldin and Calinski-Harabasz scores for the three methods."],
             code='''# 3.1 Dendrogram and cut
# TODO

# 3.2 Agreement with k-means
# TODO

# 3.3 k-distance plot, then DBSCAN
# TODO: NearestNeighbors(n_neighbors=5).fit(X).kneighbors(X)

# 3.4 Comparison table
# TODO''',
             questions=["Which method would you trust for this data, and what does DBSCAN's noise group tell you about these customers?"]),
        dict(title="Build personas", points=25,
             text="Turn your chosen clustering into something marketing can use.",
             items=["Show the mean of each original (unscaled) feature per cluster, plus cluster size.",
                    "Make a chart that shows how each cluster differs from the average customer.",
                    "Give each cluster a short name and a one-sentence description, and propose one marketing action per cluster."],
             code='''# 4.1 Cluster profiles in original units
# TODO

# 4.2 Profile chart (standardized means per cluster)
# TODO''',
             questions=["Write the persona table: name, size, description, recommended action."]),
        dict(title="Check stability", points=15,
             text="Segments are only useful if they do not change every time you rerun the analysis.",
             items=["Refit your final model with 10 different random seeds and report the adjusted Rand index between each run and the first.",
                    "Refit on 10 random 80% subsamples and check whether the cluster centers (in original units) stay similar."],
             code='''# 5.1 Different seeds
# TODO

# 5.2 Subsamples
# TODO''',
             questions=["Are your segments stable enough to build a campaign on? What would you tell the marketing team about their limitations?"]),
    ],
    deliverables=[
        "Your completed <code>Module10A_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The persona table and all written answers.",
        "Labeled plots: elbow and silhouette, silhouette plots, dendrogram, k-distance plot, profile chart.",
    ],
    rubric=[
        ("1. Explore and scale", 15, "Clear exploration, correct scaling, raw vs scaled comparison explained."),
        ("2. Choose k", 20, "Both criteria computed and plotted, silhouette plots, a justified k."),
        ("3. Other methods", 25, "Correct dendrogram cut, k-distance-based eps, complete comparison table, thoughtful interpretation."),
        ("4. Personas", 25, "Accurate profiles, informative chart, clear names, descriptions and actions."),
        ("5. Stability", 15, "Seed and subsample checks done correctly with an honest conclusion."),
    ],
)
