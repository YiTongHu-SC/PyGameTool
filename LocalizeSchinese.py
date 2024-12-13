import pandas as pd
from opencc import OpenCC
from google_trans_new import google_translator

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

# 创建一个翻译器对象
translator = google_translator(timeout=10)

# 创建一个简体中文转繁体中文的转换器
t2tw_converter = OpenCC("t2tw")

# 创建空列
df["tchinese"] = ""
df["english"] = ""
df["korean"] = ""
df["japanese"] = ""

# 遍历schinese列
for index, row in df.iterrows():
    # 将简体中文转换为繁体中文
    df.loc[index, "tchinese"] = t2tw_converter.convert(row["schinese"])

    # 将简体中文翻译为英文
    df.loc[index, "english"] = translator.translate(row["schinese"], "en").text

    # 将简体中文翻译为韩文
    df.loc[index, "korean"] = translator.translate(row["schinese"], "ko").text

    # 将简体中文翻译为日文
    df.loc[index, "japanese"] = translator.translate(row["schinese"], "ja").text

# 将结果保存为csv文件
df.to_csv(output_file)
print("翻译结果的前几行：")
print(df.head())