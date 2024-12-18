import os
import pandas as pd

# 将xlsx数据格式转化为json，用于Unity类的实体化

project_root = os.path.join(
    "F:\\", "Projects", "RaccoonProto2", "Assets", "Resources", "Data"
)
read_file_path = os.path.join(project_root, "Excel")
out_file_path = os.path.join(project_root, "GameSheets")

ignores = ["小浣熊-设计表.xlsx"]
header = 0
skip = [1]
out_file_end = ".txt"
read_file_end = ".xlsx"

for root, dirs, files in os.walk(read_file_path):
    for file in files:
        if file[0] == "~":
            continue
        if not file.endswith(read_file_end):
            continue
        if file in ignores:
            continue
        read_file_name = os.path.join(read_file_path, file)
        dtype_info = pd.read_excel(read_file_name, header=None, skiprows=1, nrows=1)
        dtype = {col: eval(dtype_info[i][0]) for i, col in enumerate(dtype_info)}
        df = pd.read_excel(
            read_file_name,
            sheet_name=0,
            header=header,
            skiprows=skip,
            dtype=dtype,
            na_filter=False,
        )
        json_str = df.to_json(orient="records", force_ascii=False)
        class_name = file.removesuffix(read_file_end)
        json_str = "{" + '"' + class_name + '"' + ":" + json_str + "}"
        out_file_name = file.replace(".xlsx", out_file_end)
        out_file_name = os.path.join(out_file_path, out_file_name)
        with open(out_file_name, "w", encoding="utf-8") as json_file:
            json_file.write(json_str)
            print("convert " + read_file_name + " to " + out_file_name)

print(" ")
print("convert complete.")
