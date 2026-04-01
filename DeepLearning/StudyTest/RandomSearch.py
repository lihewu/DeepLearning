from sklearn.model_selection import RandomizedSearchCV
from scipy.stats import randint, uniform

# 假设我们定义以下搜索网格
param_grid = {
    'C': [0.1, 1, 10, 100],           # 正则化强度，4个候选值
    'gamma': [0.001, 0.01, 0.1, 1]    # 核函数系数，4个候选值
}
# 网格搜索将尝试 4 * 4 = 16 种不同的组合
