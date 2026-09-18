import requests
import json
import os
import time
from dotenv import load_dotenv

#从环境变量获取代理配置
def get_proxies():
    load_dotenv()
    http_proxy = os.getenv("HTTP_PROXY")
    https_proxy = os.getenv("HTTPS_PROXY")
    
    proxies = {}
    if http_proxy:
        proxies['http'] = http_proxy
    if https_proxy:
        proxies['https'] = https_proxy
    
    return proxies if proxies else None

#查询指定城市的天气
def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1"
    
    max_retries = 3
    last_error = None
    
    for attempt in range(max_retries):
        try:
            proxies = get_proxies()
            response = requests.get(url, timeout=30, proxies=proxies)
            response.raise_for_status()
            
            data = response.json()
            
            current_condition = data["current_condition"][0]
            
            temperature = current_condition["temp_C"]
            humidity = current_condition["humidity"]
            description = current_condition["weatherDesc"][0]["value"]
            wind_speed = current_condition["windspeedKmph"]
            
            result = f"当前{city}的天气：\n"
            result += f"  温度：{temperature}°C\n"
            result += f"  湿度：{humidity}%\n"
            result += f"  天气状况：{description}\n"
            result += f"  风速：{wind_speed} km/h"
            
            return result
        
        except requests.exceptions.Timeout as e:
            last_error = f"查询{city}天气超时（尝试 {attempt + 1}/{max_retries}）"
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # 指数退避：1, 2, 4秒,不要压力服务器
                time.sleep(wait_time)
                continue
            else:
                return f"查询{city}天气超时，请检查网络连接"
        
        except requests.exceptions.ConnectionError as e:
            last_error = f"网络连接错误（尝试 {attempt + 1}/{max_retries}）"
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt
                time.sleep(wait_time)
                continue
            else:
                return f"网络连接错误，无法查询{city}天气"
        
        except requests.exceptions.HTTPError as e:
            if hasattr(e.response, 'status_code') and e.response.status_code == 404:
                return f"城市 '{city}' 未找到，请检查城市名称是否正确"
            else:
                last_error = f"HTTP错误 {e.response.status_code if hasattr(e, 'response') else '未知'}: {str(e)}"
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt
                    time.sleep(wait_time)
                    continue
                else:
                    return f"HTTP错误 {e.response.status_code if hasattr(e, 'response') else '未知'}: {str(e)}"
        
        except (KeyError, IndexError, json.JSONDecodeError) as e:
            return f"解析天气数据时出错: {str(e)}"
        
        except Exception as e:
            last_error = f"未知错误: {str(e)}"
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt
                time.sleep(wait_time)
                continue
            else:
                return f"未知错误: {str(e)}"
    
    return f"查询{city}天气失败，请稍后重试"