import pandas as pd
from opencc import OpenCC
from googletrans import Translator

# 文本翻译。将简体中文分别翻译为其他语种

# 文件路径
path_to_file = """data/localization_origin.csv"""
output_file = """data/localization.csv"""
MAX_COLS = 6
# 读取CSV文件
df = pd.read_csv(path_to_file, encoding="utf-8", usecols=range(0, MAX_COLS))
print("数据基本信息：")
df.info()
print("数据的前几行：")
print(df.head())
