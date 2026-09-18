import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from llm_integration import LLMIntegration
from tools.weather import get_weather
from tools.article import generate_story

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_menu():
    print("\n" + "=" * 50)
    print("           LangChain 工具集 - 主菜单")
    print("=" * 50)
    print("1. 与LLM对话（DeepSeek）")
    print("2. 查询天气")
    print("3. 生成故事")
    print("4. 清空对话记忆")
    print("5. 退出程序")
    print("=" * 50)

def llm_chat_mode(llm):
    print("\n进入LLM对话模式（输入 'quit' 返回主菜单）")
    print("当前对话记忆长度:", llm.get_memory_length())
    
    while True:
        user_input = input("\n你: ").strip()
        
        if user_input.lower() == 'quit':
            print("返回主菜单...")
            break
        
        if not user_input:
            print("输入不能为空，请重新输入")
            continue
        
        print("DeepSeek: ", end="", flush=True)
        response = llm.chat(user_input)
        print(response)

def weather_query_mode():
    print("\n进入天气查询模式（输入 'quit' 返回主菜单）")
    
    while True:
        city = input("\n请输入城市名称: ").strip()
        
        if city.lower() == 'quit':
            print("返回主菜单...")
            break
        
        if not city:
            print("城市名称不能为空，请重新输入")
            continue
        
        print(f"正在查询{city}的天气...")
        weather_info = get_weather(city)
        print(weather_info)

def story_generation_mode():
    print("\n进入故事生成模式（输入 'quit' 返回主菜单）")
    
    while True:
        topic = input("\n请输入故事主题: ").strip()
        
        if topic.lower() == 'quit':
            print("返回主菜单...")
            break
        
        if not topic:
            print("故事主题不能为空，请重新输入")
            continue
        
        style = input("请输入故事风格（例如：科幻、奇幻、悬疑等）: ").strip()
        if not style:
            style = "通用"
        
        length = input("请输入故事长度（例如：短篇、中篇、长篇）: ").strip()
        if not length:
            length = "短篇"
        
        print(f"正在生成故事...")
        result = generate_story(topic, style, length)
        print(result)
        
        choice = input("\n是否继续生成故事？(y/n): ").strip().lower()
        if choice != 'y':
            print("返回主菜单...")
            break

def main():
    llm = None
    try:
        llm = LLMIntegration()
        print("LLM集成初始化成功！")
    except Exception as e:
        print(f"LLM集成初始化失败: {e}")
        print("部分功能可能无法使用")
    
    while True:
        print_menu()
        
        try:
            choice = input("\n请选择功能 (1-5): ").strip()
            
            if choice == '1':
                if llm is None:
                    print("LLM功能不可用，请检查配置")
                else:
                    llm_chat_mode(llm)
            
            elif choice == '2':
                weather_query_mode()
            
            elif choice == '3':
                if llm is None:
                    print("LLM功能不可用，无法生成故事")
                else:
                    story_generation_mode()
            
            elif choice == '4':
                if llm is None:
                    print("LLM功能不可用")
                else:
                    llm.clear_memory()
                    print("对话记忆已清空")
            
            elif choice == '5':
                print("\n感谢使用，再见！")
                break
            
            else:
                print("无效选择，请重新输入")
        
        except KeyboardInterrupt:
            print("\n\n检测到中断信号，正在退出...")
            break
        except Exception as e:
            print(f"发生错误: {e}")

if __name__ == "__main__":
    main()