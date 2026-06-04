import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import numpy as np

# 设置全局样式
sns.set_theme(style="whitegrid")
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

def load_data():
    """加载数据文件"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(current_dir, "bilibili_分区统计结果.xlsx")
    try:
        df = pd.read_excel(data_path)
        print("数据加载成功，所有数据：")
        print(df)  # 直接打印整个DataFrame
        return df
    except Exception as e:
        raise Exception(f"数据加载失败: {e}")

def create_output_dir():
    """创建输出目录"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(current_dir, "分组条形图输出")
    os.makedirs(output_dir, exist_ok=True)
    return output_dir

def plot_play_bar(df, output_dir):
    """绘制播放量单独条形图"""
    plt.figure(figsize=(12, 6))
    
    # 按播放量排序
    df_sorted = df.sort_values('播放量', ascending=False)
    
    # 创建条形图
    barplot = sns.barplot(x='分区', y='播放量', data=df_sorted, 
                         palette="Blues_d", alpha=0.8)
    
    # 添加数据标签
    for p in barplot.patches:
        height = p.get_height()
        barplot.text(p.get_x() + p.get_width()/2., height + 0.1,
                    f'{height:,.0f}', ha='center', va='bottom')
    
    plt.title('各分区平均播放量对比', fontsize=14, pad=20)
    plt.xlabel('')
    plt.ylabel('播放量', fontsize=12)
    plt.xticks(rotation=15)
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '1_播放量条形图.png'), 
               dpi=300, bbox_inches='tight')
    plt.close()
    print("已生成播放量单独条形图")

def plot_interaction_bars(df, output_dir):
    """绘制四个互动指标组合条形图"""
    plt.figure(figsize=(14, 7))
    
    # 准备数据
    metrics = ['点赞数', '投币数', '收藏数', '转发数']
    df_melted = df.melt(id_vars=['分区'], 
                        value_vars=metrics,
                        var_name='指标', 
                        value_name='数值')
    
    # 创建分组条形图
    barplot = sns.barplot(x='分区', y='数值', hue='指标', 
                         data=df_melted, palette="viridis",
                         alpha=0.8, edgecolor='white', linewidth=0.5)
    
    # 调整图例位置
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    
    plt.title('各分区互动指标对比', fontsize=14, pad=20)
    plt.xlabel('')
    plt.ylabel('互动指标数值', fontsize=12)
    plt.xticks(rotation=15)
    
    # 自动调整布局
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '2_互动指标条形图.png'), 
               dpi=300, bbox_inches='tight')
    plt.close()
    print("已生成互动指标组合条形图")

if __name__ == "__main__":
    try:
        # 加载数据
        data = load_data()
        
        # 创建输出目录
        output_dir = create_output_dir()
        
        # 生成可视化图表
        plot_play_bar(data, output_dir)
        plot_interaction_bars(data, output_dir)
        
        print(f"\n所有图表已保存至：{output_dir}")
        
    except Exception as e:
        print(f"程序执行出错: {e}")