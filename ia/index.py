import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pandas.plotting import scatter_matrix
from pathlib import Path
import tarfile
import urllib.request
from sklearn.neighbors import KNeighborsRegressor 
from sklearn.model_selection import train_test_split, StratifiedShuffleSplit, cross_val_score
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OrdinalEncoder, OneHotEncoder
from sklearn.metrics.pairwise import rbf_kernel
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.compose import TransformedTargetRegressor, make_column_selector, make_column_transformer, ColumnTransformer
from sklearn.metrics import root_mean_squared_error
from sklearn.pipeline import make_pipeline, FunctionTransformer
from sklearn.tree import DecisionTreeRegressor


def load_housing_data():
    tarball_path = Path("datasets/housing.tgz")
    if not tarball_path.is_file():
        Path("datasets").mkdir(parents=True, exist_ok=True)
        url = "https://github.com/ageron/data/raw/main/housing.tgz"
        urllib.request.urlretrieve(url, tarball_path)
        with tarfile.open(tarball_path) as housing_tarball:
            housing_tarball.extractall(path="datasets", filter="data")

    return pd.read_csv(Path("datasets/housing/housing.csv"))
        


housing_full = load_housing_data()
housing_full["income_cat"] = pd.cut(housing_full["median_income"], bins=[0.,1.5,3.0,4.5,6.,np.inf], labels=[1,2,3,4,5])

splitter = StratifiedShuffleSplit(n_splits=10, test_size=0.2, random_state=42)

strat_splits = []

for train_index, test_index in splitter.split(housing_full, housing_full["income_cat"]):
    strat_train_set_n = housing_full.iloc[train_index]
    strat_test_set_n = housing_full.iloc[test_index]
    strat_splits.append([strat_train_set_n,strat_test_set_n])


strat_train_set, strat_test_set = strat_splits[0]


train_set, test_set = train_test_split(housing_full, test_size=0.2, random_state=10)



attributes = ["median_house_value", "median_income", "total_rooms",
              "rooms_per_house"]


housing = strat_train_set.drop(columns="median_house_value")
housing_labels = strat_train_set["median_house_value"].copy()


imputer = SimpleImputer(strategy="median")

housing_num = housing.select_dtypes(include=[np.number])

imputer.fit(housing_num)


X = imputer.transform(housing_num)


housing_tr = pd.DataFrame(X, columns=housing_num.columns, index=housing_num.index)

cat_encoder = OneHotEncoder(handle_unknown="ignore")

housing_cat_1hot = cat_encoder.fit_transform(housing[["ocean_proximity"]])


df_test_unknown = pd.DataFrame({"ocean_proximity": ["<2H OCEAN", "ISLAND"]})

df_output = pd.DataFrame(cat_encoder.transform(df_test_unknown).toarray(), columns=cat_encoder.get_feature_names_out(), index=df_test_unknown.index)


std_scaler = StandardScaler()


housing_num_std_scaled = std_scaler.fit_transform(housing_num)

housing["housing_median_age"].hist(bins=50)

age_simil_35 = rbf_kernel(housing[["housing_median_age"]], [[35]], gamma=0.1)

housing["age_simil_35"] = age_simil_35


num_pipeline = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
cat_pipeline = make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore"))



# Pipeline

def column_ratio(X):
    return X[:, [0]] / X[:, [1]]


def ratio_name(_, features_names_in):
    return ["ratio"]

def ratio_pipeline():
    return make_pipeline(
        SimpleImputer(strategy="median"),
        FunctionTransformer(column_ratio, feature_names_out=ratio_name),
        StandardScaler()
    )


log_pipeline = make_pipeline(
    SimpleImputer(strategy="median"),
    FunctionTransformer(np.log, feature_names_out="one-to-one"),
    StandardScaler()
)



default_num_pipeline = make_pipeline(
    SimpleImputer(strategy="median"),
    StandardScaler()
)


preprocessing = ColumnTransformer([
    ("bedrooms", ratio_pipeline(), ["total_bedrooms", "total_rooms"]),
    ("rooms_per_house", ratio_pipeline(), ["total_rooms", "households"]),
    ("people_per_house", ratio_pipeline(), ["population", "households"]),
    ("log", log_pipeline, ["total_bedrooms", "total_rooms", "population", "households", "median_income"]),
    ("cat", cat_pipeline, make_column_selector(dtype_include=object))
], remainder=default_num_pipeline)


tree_reg = make_pipeline(preprocessing, DecisionTreeRegressor(random_state=42, max_depth=3))



tree_rmses = -cross_val_score(tree_reg, housing, housing_labels, scoring="neg_root_mean_squared_error", cv=10)

print(pd.Series(tree_rmses).describe())