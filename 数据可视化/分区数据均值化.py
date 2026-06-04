import pandas as pd
import os

# 定义文件夹路径（使用更可靠的路径获取方式）
current_dir = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(current_dir, "../数据处理")  # 使用绝对路径
output_folder = current_dir  # 当前目录

# 检查文件夹是否存在
if not os.path.exists(data_folder):
    raise FileNotFoundError(f"数据处理文件夹不存在: {data_folder}")

# 目标文件名
filenames = [
    "bilibili_动画_rank.xlsx",
    "bilibili_鬼畜_rank.xlsx",
    "bilibili_音乐_rank.xlsx",
    "bilibili_游戏_rank.xlsx",
    "bilibili_知识_rank.xlsx"
]

# 想要统计的列名
columns_to_avg = ['播放量', '点赞数', '投币数', '收藏数', '转发数', '评论数']

# 存放结果
results = []

# 遍历每个文件
for file in filenames:
    try:
        # 构建完整文件路径
        file_path = os.path.join(data_folder, file)
        
        # 检查文件是否存在
        if not os.path.exists(file_path):
            print(f"警告: 文件 {file} 不存在，跳过处理")
            continue
            
        # 读取Excel文件
        df = pd.read_excel(file_path)
        print(f"成功读取文件: {file}")
        
        # 检查必要的列是否存在
        missing_cols = [col for col in columns_to_avg if col not in df.columns]
        if missing_cols:
            print(f"警告: 文件 {file} 缺少列 {missing_cols}，跳过处理")
            continue

        # 去掉空行，确保数据干净
        df = df.dropna(subset=columns_to_avg)
        
        # 如果所有数据都被移除了
        if df.empty:
            print(f"警告: 文件 {file} 没有有效数据，跳过处理")
            continue

        # 统一列数据为数值（去除可能的非数字格式，如 '1.2万'）
        for col in columns_to_avg:
            # 先转换为字符串，再处理万单位
            df[col] = df[col].astype(str).str.replace('万', 'e4')
            # 转换为数值，无法转换的设为NaN
            df[col] = pd.to_numeric(df[col], errors='coerce')
            # 移除NaN值
            df = df.dropna(subset=[col])

        # 计算平均值
        averages = df[columns_to_avg].mean()

        # 加入分区名（从文件名提取）
        section_name = file.split('_')[1]
        row = {'分区': section_name}
        row.update(averages.to_dict())
        results.append(row)

    except Exception as e:
        print(f"处理文件 {file} 时出错：{str(e)}")
        continue

# 如果有结果才创建DataFrame
if results:
    # 创建结果 DataFrame
    summary_df = pd.DataFrame(results)
    
    # 保存到 Excel（在当前目录）
    output_file = os.path.join(output_folder, "bilibili_分区统计结果.xlsx")
    summary_df.to_excel(output_file, index=False)
    print(f"统计结果已保存到 {output_file}")
else:
    print("没有有效的数据可以保存")