import pandas as pd

# Steam成就本地化格式转换
# 将Steam成就的Csv表转换为Steamwork接受的vdf格式


# 引号函数，给字符串额外加引号
def get_quotes(content):
    return '"' + content + '"'


# 文件路径
path_to_file = """data/localization_origin.xlsx"""
output_file = """output/localization.vdf"""
brac_0 = "{"
brac_1 = "}"
token = "token"
endline = "\n"
tab_char1 = "    "
tab_char2 = "    " + "    "
tab_char3 = "    " + "    " + "    "
MAX_COLS = 6

read_data = pd.read_excel(path_to_file, usecols=range(0, MAX_COLS))

with open(output_file, mode="w", encoding="utf-8") as fp:
    fp.writelines(get_quotes("lang") + endline)
    fp.writelines(brac_0 + endline)
    for col in read_data.columns:
        if col == token:
            continue
        # write per lang
        # write per token
        fp.writelines(tab_char1 + get_quotes(col) + endline)
        fp.writelines(tab_char1 + brac_0 + endline)
        fp.writelines(tab_char2 + get_quotes("Tokens") + endline)
        fp.writelines(tab_char2 + brac_0 + endline)
        for index, row in read_data.iterrows():
            new_line = tab_char3 + get_quotes(row[token]) + " " + get_quotes(row[col])
            fp.writelines(new_line + endline)
        fp.writelines(tab_char2 + brac_1 + endline)
        fp.writelines(tab_char1 + brac_1 + endline)
    fp.writelines(brac_1 + endline)


print("Task Complete.")
