import requests
from openpyxl import Workbook

def get_bilibili_rank():
    url = "https://api.bilibili.com/x/web-interface/ranking/v2"
    params = {"rid": 119, "type": "all"}  # rid=119表示鬼畜分区
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Referer": "https://www.bilibili.com",
        "cookie":"buvid4=8DAA86E8-4158-E36A-D428-AFD4AE3A3F6A91652-023090620-SRyAk23v8Qqufm507ps2CA%3D%3D; buvid_fp_plain=undefined; header_theme_version=CLOSE; enable_web_push=DISABLE; buvid3=FFD93F84-FD1A-ABA9-543F-32A4CB34A1C545265infoc; b_nut=1726502245; _uuid=810653833-9AF6-10AB10-4144-4DFBC25CF5E145716infoc; rpdid=|(u~)|mYRJJR0J'u~km|RJ~)Y; DedeUserID=3494359402023068; DedeUserID__ckMd5=110f80e6ef5cc98d; hit-dyn-v2=1; home_feed_column=5; SESSDATA=eb8a467d%2C1754836861%2Cebc3f%2A22CjB6YTw9_spwRWLqb7CeBPc0Qe0xBkyQnCWJtpHM6lRG3QGYZ3C-KVYCAhTDhNCKcxoSVjRPbmVYVktxTWpfS2dGRG1fOS1DQm45SDBZWXY2UHpTUWRKMkotQldkRWJud1FvVjgyQ0d2ck1XZ2dNY2YwcFluR3lPZllXZDB0a3ZJQjdySTJac1NnIIEC; bili_jct=475a56039af91a99b9f500958af56313; sid=4ud6im0l; enable_feed_channel=ENABLE; browser_resolution=1528-738; dy_spec_agreed=1; fingerprint=f1d980e06f859d3dc19a6ec9196df826; buvid_fp=f1d980e06f859d3dc19a6ec9196df826; PVID=2; CURRENT_QUALITY=116; bsource=search_bing; bp_t_offset_3494359402023068=1074544063761350656; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NDkyODkzOTMsImlhdCI6MTc0OTAzMDEzMywicGx0IjotMX0.ixss9n1f1HmlJzwZ9jPXJIu7KTjKjwLDCqCHLhY11kw; bili_ticket_expires=1749289333; bmg_af_switch=1; bmg_src_def_domain=i2.hdslb.com; b_lsid=BFF22A7B_1973E8E9456; CURRENT_FNVAL=2000"   
    }

    try:
        # 1. 发送请求获取数据
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()

        # 2. 检查API返回状态
        if data.get("code") != 0:
            print("请求失败:", data.get("message"))
            return

        # 3. 提取视频列表
        video_list = data.get("data", {}).get("list", [])
        if not video_list:
            print("未获取到视频数据")
            return

        # 4. 创建Excel工作簿
        wb = Workbook()
        ws = wb.active
        ws.title = "B站鬼畜分区排行榜"
        
        # 5. 写入表头（新增点赞、投币、收藏、转发、评论）
        headers = [
            "排名", "标题", "UP主", "播放量", "弹幕数", 
            "点赞数", "投币数", "收藏数", "转发数", "评论数", 
            "视频链接"
        ]
        ws.append(headers)

        # 6. 写入数据
        for idx, video in enumerate(video_list, start=1):
            stat = video.get("stat", {})  # 统计数据字段
            row = [
                idx,  # 排名
                video.get("title"),
                video.get("owner", {}).get("name"),
                stat.get("view", 0),      # 播放量
                stat.get("danmaku", 0),   # 弹幕数
                stat.get("like", 0),      # 点赞数
                stat.get("coin", 0),      # 投币数
                stat.get("favorite", 0),  # 收藏数
                stat.get("share", 0),     # 转发数
                stat.get("reply", 0),     # 评论数
                f'https://www.bilibili.com/video/{video.get("bvid")}'  # 视频链接
            ]
            ws.append(row)

        # 7. 保存Excel文件
        filename = "bilibili_鬼畜_rank.xlsx"
        wb.save(filename)
        print(f"数据已保存到 {filename}")

    except Exception as e:
        print("发生错误:", e)

if __name__ == "__main__":
    get_bilibili_rank()