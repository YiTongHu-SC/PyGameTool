"""
断句工具，将文本按照标点和文本结构进行分句
"""

import configparser

config = configparser.ConfigParser()
config.read("config\\config_ss.ini", encoding="utf-8")

read_file = config.get("path", "read_file_path") + config.get("file", "read_file_end")
out_file = config.get("path", "out_file_path") + config.get("file", "out_file_end")
maximum_word_count = (int)(config.get("content", "maximum_word_count"))
maximum_word_count_fold = maximum_word_count // 2
word_cont_excess = (int)(config.get("content", "word_cont_excess"))
separator = config.get("content", "separator")
separator_short = config.get("content", "separator_short")
segments = []
result = []


def get_sentence_split(sentence):
    """
    分割句子，包含逗号
    """
    sentence_seg = []
    sentence_sp = sentence.split(separator_short)
    for si in sentence_sp:
        if len(si) > maximum_word_count_fold:
            sentence_seg += get_long_split(si)
        else:
            sentence_seg.append(si + separator_short)
    if(sentence_seg[-1][-1] == separator_short):
        sentence_seg[-1]= f"{sentence_seg[-1][:-1]}{separator}"
    else:
        sentence_seg[-1] =  sentence_seg[-1] + separator
    return sentence_seg

def get_long_split(sentence):
    """
    割长句，无逗号，保证分割长度不超过最大长度

    sentence ：输入句子
    """
    split_num = (len(sentence) // maximum_word_count_fold) + 1
    word_count = len(sentence) // split_num
    complete = False
    start = 0
    end = 0
    sentence_seg = []
    while not complete:
        end = start + word_count
        if end + word_cont_excess >= len(sentence):
            end = len(sentence)
            sentence_seg.append(sentence[start:end])
            complete = True
        else:
            sentence_seg.append(sentence[start:end])
            start = end
    return sentence_seg


# 首次分割，按照标点符号分割为短句
with open(read_file, "r", encoding="utf-8") as read_content:
    for sentence in read_content:
        for si in sentence.split(separator):
            if si == "\n" or len(si) == 0:
                continue
            # 短句分割
            segments += get_sentence_split(si)

# 拼接，将过短的句子拼接为长句
start = 0
index = 0
succeed = False
while not succeed:
    new_seg = ""
    index = start
    segment_len = 0
    while segment_len < maximum_word_count and index < len(segments):
        segment_len += len(segments[index])
        index += 1
    new_seg = new_seg.join(segments[start:index])
    new_seg += '\n'
    result.append(new_seg)
    start = index
    if(start >= len(segments)):
        succeed = True

with open(out_file, 'w',encoding="utf-8") as file:
    for line in result:
        file.write(line)
print("complete.")
