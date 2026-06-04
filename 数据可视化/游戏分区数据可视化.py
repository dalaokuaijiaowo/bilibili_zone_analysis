import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 创建保存结果的文件夹
output_dir = r'C:\Users\21505\Desktop\B站分区视频数据分析\数据可视化\游戏排行榜可视化结果'
os.makedirs(output_dir, exist_ok=True)

# 读取数据
file_path = r'C:\Users\21505\Desktop\B站分区视频数据分析\数据处理\bilibili_游戏_rank.xlsx'
df = pd.read_excel(file_path)

# 按不同指标排序并可视化
metrics = ['播放量', '弹幕数', '点赞数', '投币数', '收藏数', '转发数', '评论数']

for metric in metrics:
    # 按指标降序排序
    sorted_df = df.sort_values(by=metric, ascending=False).head(20)

    # 创建图表
    plt.figure(figsize=(12, 8))
    sns.barplot(x=metric, y='标题', data=sorted_df, palette='viridis')

    # 添加数据标签
    for i, value in enumerate(sorted_df[metric]):
        plt.text(value, i, f' {value:,}', va='center', fontsize=10)

    plt.title(f'B站游戏排行榜 - {metric}TOP20')
    plt.xlabel(metric)
    plt.ylabel('视频标题')
    plt.tight_layout()

    # 保存图表
    save_path = f'{output_dir}/{metric}_TOP20.png'
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()

    print(f'已保存: {save_path}')

# 创建综合热力图（相关性分析）
plt.figure(figsize=(10, 8))
numeric_cols = ['播放量', '弹幕数', '点赞数', '投币数', '收藏数', '转发数', '评论数']
corr = df[numeric_cols].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', center=0)
plt.title('各指标相关性热力图')
save_path = f'{output_dir}/指标相关性热力图.png'
plt.savefig(save_path, dpi=300, bbox_inches='tight')
plt.close()
print(f'已保存: {save_path}')

# 创建综合箱线图
plt.figure(figsize=(12, 6))
melted_df = pd.melt(df[numeric_cols])
sns.boxplot(x='variable', y='value', data=melted_df)
plt.title('各指标数据分布箱线图')
plt.xlabel('指标')
plt.ylabel('数值')
plt.xticks(rotation=45)
save_path = f'{output_dir}/指标数据分布箱线图.png'
plt.savefig(save_path, dpi=300, bbox_inches='tight')
plt.close()
print(f'已保存: {save_path}')

print('所有可视化已完成！')