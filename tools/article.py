import os
import sys
import datetime

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from llm_integration import LLMIntegration

def generate_story(topic, style, length):
    """
    根据给定的主题、风格和长度生成故事并保存为文件
    
    Args:
        topic (str): 故事主题
        style (str): 故事风格（例如：奇幻、科幻、悬疑等）
        length (str): 故事长度（例如：短篇、中篇、长篇）
    
    Returns:
        str: 保存的文件路径，如果出错则返回错误信息
    """
    try:
        llm = LLMIntegration()
        
        prompt = f"请写一个{length}的{style}风格故事，主题是：{topic}。\n"
        prompt += "要求故事内容完整，情节吸引人，语言生动。\n"
        prompt += "请直接输出故事内容，不要添加额外的说明或注释。"
        
        story_content = llm.chat(prompt)
        
        if story_content.startswith("Error during LLM chat:"):
            return story_content
        
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"story_{timestamp}.txt"
        
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"主题：{topic}\n")
            f.write(f"风格：{style}\n")
            f.write(f"长度：{length}\n")
            f.write(f"生成时间：{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 50 + "\n")
            f.write(story_content)
        
        return f"故事已保存到文件：{filename}"
    
    except ImportError:
        return "错误：无法导入LLM集成模块，请检查llm_integration.py文件"
    except Exception as e:
        return f"生成故事时出错：{str(e)}"

def test_story():
    """测试故事生成功能"""
    print("测试故事生成功能...")
    
    test_cases = [
        {"topic": "人工智能与人类的未来", "style": "科幻", "length": "短篇"},
        {"topic": "森林中的神秘冒险", "style": "奇幻", "length": "短篇"},
    ]
    
    for test in test_cases:
        print(f"\n生成故事 - 主题: {test['topic']}, 风格: {test['style']}, 长度: {test['length']}")
        result = generate_story(test["topic"], test["style"], test["length"])
        print(result)

if __name__ == "__main__":
    test_story()