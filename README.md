# B站排行榜数据分析系统

## 项目概述
本项目是一个完整的B站排行榜数据采集、处理与可视化系统，实现了从B站爬取多分区排行榜数据、进行数据清洗分析、并生成多种可视化图表的功能。符合Python程序设计期末考试"困难档"要求。

## 着重强调
### 为预防B站反爬，请在检验代码前更新数据爬取以及数据处理文件夹中的cokkie，方法如下
电脑打开B站，按F12，![alt text](image.png)
点击网络一栏，刷新浏览器，点击all，在标头里寻找cookie一栏，复制，粘贴到代码中
![alt text](image-1.png)

## 文件结构说明
C:.
│ directory_tree.txt
│ README.md
│
├─数据可视化
│ │ bilibili_分区统计结果.xlsx # 各分区综合统计结果
│ │ 分区数据均值化.py # 数据标准化处理脚本
│ │ 动画分区数据可视化.py # 动画分区可视化脚本
│ │ 综合分区对比.py # 多分区对比分析脚本
│ │
│ ├─分组条形图输出
│ │ 1_播放量条形图.png # 播放量分组对比图
│ │ 2_互动指标条形图.png # 互动指标对比图
│ │
│ └─游戏排行榜可视化结果
│ 弹幕数_TOP20.png # 弹幕数TOP20可视化
│ 投币数_TOP20.png # 投币数TOP20可视化
│ 指标数据分布箱线图.png # 数据分布分析图
│ 指标相关性热力图.png # 指标相关性分析
│ 播放量_TOP20.png # 播放量TOP20可视化
│ 收藏数_TOP20.png # 收藏数TOP20可视化
│ 点赞数_TOP20.png # 点赞数TOP20可视化
│ 评论数_TOP20.png # 评论数TOP20可视化
│ 转发数_TOP20.png # 转发数TOP20可视化
│
├─数据处理
│ bilibili_动画_rank.xlsx # 动画分区原始数据
│ bilibili_游戏_rank.xlsx # 游戏分区原始数据
│ bilibili_知识_rank.xlsx # 知识分区原始数据
│ bilibili_音乐_rank.xlsx # 音乐分区原始数据
│ bilibili_鬼畜_rank.xlsx # 鬼畜分区原始数据
│ 动画分区爬取.py # 动画分区爬取脚本
│ 游戏分区爬取.py # 游戏分区爬取脚本
│ 知识分区爬取.py # 知识分区爬取脚本
│ 音乐分区爬取.py # 音乐分区爬取脚本
│ 鬼畜分区爬取.py # 鬼畜分区爬取脚本
│
└─数据爬取
bilibili_ranking.html # 爬取的原始HTML页面
B站排行榜.py # 主爬取程序


## 功能实现
#### 按以下顺序执行
### 1. 数据爬取模块
这是一个简单的Python脚本，用于抓取Bilibili（B站）的排行榜数据并将其保存为HTML文件。

#### 功能概述
通过Bilibili官方API获取全站排行榜数据
将获取的数据格式化为美观的HTML页面
自动保存到脚本所在目录

#### 依赖项
Python 3.x
requests库

脚本将在同一目录下生成bilibili_ranking.html文件
#### 代码结构
fetch_bilibili_ranking()函数
功能：获取B站排行榜数据
使用Bilibili官方API：https://api.bilibili.com/x/web-interface/ranking/v2
包含必要的请求头信息，包括User-Agent和cookie
处理可能的请求异常

save_as_html(data, filename)函数
功能：将API返回的数据保存为HTML文件
参数：
data: API返回的JSON数据
filename: 保存的文件名（默认为"bilibili_ranking.html"）

#### 特点：
自动生成包含时间戳的标题
美观的CSS样式
包含视频标题（带链接）、UP主信息和统计数据

#### 输出示例
生成的HTML文件包含：

页面标题和更新时间
按排名排序的视频列表（1-100）
每个视频项包含：
排名
标题（链接到B站视频页面）
UP主名称
统计数据（播放量、弹幕数、点赞数）

### 2. 数据处理模块
这是一个Python脚本，专门用于抓取Bilibili分区的排行榜数据，并将结果保存为Excel文件。

#### 功能概述
通过Bilibili官方API获取动画分区(rid=1)排行榜数据
提取详细的视频统计信息（播放量、弹幕数、点赞数等）
将数据整理为结构化的Excel表格
自动生成包含视频链接的完整数据报告
#### 依赖项
Python 3.x
requests库 - 用于HTTP请求
openpyxl库 - 用于Excel文件操作

脚本将在当前目录下生成bilibili_动画_rank.xlsx文件
#### 代码结构详解
get_bilibili_rank()函数
​​API配置​​：
使用Bilibili官方API端点：https://api.bilibili.com/x/web-interface/ranking/v2
设置参数rid=1指定动画分区
包含完整的请求头信息，包括User-Agent和cookie
​
#### ​数据处理流程​​：
发送HTTP请求并验证响应状态
检查API返回码(code=0表示成功)
提取视频列表数据(list字段)

#### ​​Excel文件操作​​：
创建新的Excel工作簿
设置工作表名称为"B站动画分区排行榜"
写入包含11个字段的表头
遍历视频数据并填充到表格中
保存为xlsx文件
输出字段说明
字段名	说明
排名	视频在排行榜中的位置
标题	视频标题
UP主	视频上传者名称
播放量	视频播放次数
弹幕数	弹幕数量
点赞数	点赞数量
投币数	投币数量
收藏数	收藏数量
转发数	转发数量
评论数	评论数量
视频链接	视频的B站完整URL
输出示例

#### 生成的Excel文件包含：

一个工作表"分区排行榜"
100条视频数据（B站排行榜默认数量）
完整的数据统计和可直接访问的视频链接

### 3. 数据可视化模块
三个代码，
分区数据均值化，对分区内的视频的数据取平均值，生成xlxs
综合分区对比，对比播放量和其他数据，生成两张图片
动画分区可视化，生成游戏分区视频排行榜


