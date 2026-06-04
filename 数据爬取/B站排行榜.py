import requests
import os
from datetime import datetime

def fetch_bilibili_ranking():
    """获取B站排行榜数据"""
    api_url = "https://api.bilibili.com/x/web-interface/ranking/v2?rid=0&type=all"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "cookie":"buvid4=8DAA86E8-4158-E36A-D428-AFD4AE3A3F6A91652-023090620-SRyAk23v8Qqufm507ps2CA%3D%3D; buvid_fp_plain=undefined; header_theme_version=CLOSE; enable_web_push=DISABLE; buvid3=FFD93F84-FD1A-ABA9-543F-32A4CB34A1C545265infoc; b_nut=1726502245; _uuid=810653833-9AF6-10AB10-4144-4DFBC25CF5E145716infoc; rpdid=|(u~)|mYRJJR0J'u~km|RJ~)Y; DedeUserID=3494359402023068; DedeUserID__ckMd5=110f80e6ef5cc98d; hit-dyn-v2=1; home_feed_column=5; SESSDATA=eb8a467d%2C1754836861%2Cebc3f%2A22CjB6YTw9_spwRWLqb7CeBPc0Qe0xBkyQnCWJtpHM6lRG3QGYZ3C-KVYCAhTDhNCKcxoSVjRPbmVYVktxTWpfS2dGRG1fOS1DQm45SDBZWXY2UHpTUWRKMkotQldkRWJud1FvVjgyQ0d2ck1XZ2dNY2YwcFluR3lPZllXZDB0a3ZJQjdySTJac1NnIIEC; bili_jct=475a56039af91a99b9f500958af56313; sid=4ud6im0l; enable_feed_channel=ENABLE; browser_resolution=1528-738; dy_spec_agreed=1; selectedMode=false; PVID=2; VIP_DEFINITION_GUIDE=1; CURRENT_QUALITY=116; bsource=search_bing; bmg_af_switch=1; bmg_src_def_domain=i2.hdslb.com; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NDkyODkzOTMsImlhdCI6MTc0OTAzMDEzMywicGx0IjotMX0.ixss9n1f1HmlJzwZ9jPXJIu7KTjKjwLDCqCHLhY11kw; bili_ticket_expires=1749289333; timeMachine=0; Hm_lvt_8a6e55dbd2870f0f5bc9194cddf32a02=1749105119; Hm_lpvt_8a6e55dbd2870f0f5bc9194cddf32a02=1749105119; HMACCOUNT=CC1D05049E9A1260; fingerprint=2b86b24c72a9a5a51fa66d683b13f18c; buvid_fp=2b86b24c72a9a5a51fa66d683b13f18c; bp_t_offset_3494359402023068=1074904076510035968; b_lsid=1108F11D9_1973F33927E; CURRENT_FNVAL=4048"
    }
    
    try:
        response = requests.get(api_url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"API请求失败: {e}")
        return None

def save_as_html(data, filename="bilibili_ranking.html"):
    """将数据保存为HTML文件"""
    if not data or "data" not in data or "list" not in data["data"]:
        print("无效的API响应数据")
        return
    
    # 获取当前脚本所在目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(script_dir, filename)
    
    # 构建HTML内容
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>B站排行榜 {datetime.now().strftime('%Y-%m-%d %H:%M')}</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1 {{ color: #fb7299; }}
            .video-item {{ margin-bottom: 15px; padding: 10px; border-bottom: 1px solid #eee; }}
            .title {{ font-weight: bold; font-size: 16px; }}
            .author {{ color: #666; }}
            .stats {{ color: #999; font-size: 14px; }}
        </style>
    </head>
    <body>
        <h1>B站排行榜</h1>
        <p>更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        <div id="ranking-list">
    """
    
    for idx, item in enumerate(data["data"]["list"], 1):
        html_content += f"""
            <div class="video-item">
                <div class="rank">#{idx}</div>
                <div class="title"><a href="https://www.bilibili.com/video/{item['bvid']}" target="_blank">{item['title']}</a></div>
                <div class="author">UP主: {item['owner']['name']}</div>
                <div class="stats">
                    播放: {item['stat']['view']} | 
                    弹幕: {item['stat']['danmaku']} | 
                    点赞: {item['stat']['like']}
                </div>
            </div>
        """
    
    html_content += """
        </div>
    </body>
    </html>
    """
    
    # 写入文件
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"成功保存到: {filepath}")
    except IOError as e:
        print(f"文件保存失败: {e}")

if __name__ == "__main__":
    ranking_data = fetch_bilibili_ranking()
    if ranking_data:
        save_as_html(ranking_data)