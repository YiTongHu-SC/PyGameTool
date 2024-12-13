import os

target_name = "作物"
replace_name = "Crop"
# read files
def rename_files(directory):
    # 遍历指定目录及其子目录下的所有文件和文件夹
    for root, dirs, files in os.walk(directory):
        for file in files:
            # 检查文件名是否包含“作物”
            if "作物" in file:
                # 构造旧文件的完整路径
                old_file = os.path.join(root, file)
                # 构造新文件名，替换“作物”为“Crop”
                new_file = file.replace(target_name, replace_name)
                # 构造新文件的完整路径
                new_file_path = os.path.join(root, new_file)
                # 重命名文件
                os.rename(old_file, new_file_path)
                print(f"Renamed '{old_file}' to '{new_file_path}'")

# 使用示例，替换为你想要遍历的目录路径
# directory_path = "F:\Projects\RaccoonProto2\Assets\Resources\Sprites\Crops"
# directory_path = "F:\Docs\C4=项目\动物农场\资源"
directory_path = "F:\Docs\C4=项目\动物农场\源文件"
rename_files(directory_path)