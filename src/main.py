# main.py
import subprocess
import sys
from pathlib import Path
import time

def run_location_analysis():
    print("=" * 60)
    print("開始運行《儒林外史》地名分析...")
    print("=" * 60)
    
    try:
        from location_analyzer import RulinWaishiAnalyzer
        
        analyzer = RulinWaishiAnalyzer()
        results = analyzer.analyze_first_15_chapters()
        
        if results:
            print("\n✅ 地名分析完成！")
            print(f"✅ 發現人物: {len(results['discovered_characters'])}人")
            print(f"✅ 涉及地點: {len(results['location_summary'])}個")
            return True
        else:
            print("\n❌ 地名分析失敗")
            return False
            
    except Exception as e:
        print(f"\n❌ 地名分析出錯: {str(e)}")
        return False

def run_streamlit_app():
    print("\n" + "=" * 60)
    print("啟動Streamlit可視化應用...")
    print("=" * 60)
    print("應用啟動中，請稍候...")
    print("如果瀏覽器沒有自動打開，請訪問: http://localhost:8501")
    print("按 Ctrl+C 停止應用")
    print("=" * 60)
    
    try:
        current_dir = Path(__file__).parent
        streamlit_script = current_dir / "streamlit_app.py"
        
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            str(streamlit_script),
            "--server.port", "8501",
            "--server.address", "localhost"
        ])
        
        return True
        
    except KeyboardInterrupt:
        print("\n👋 應用已停止")
        return True
    except Exception as e:
        print(f"\n❌ 啟動Streamlit應用失敗: {str(e)}")
        return False

def check_dependencies():
    print("檢查依賴環境...")
    
    required_packages = [
        'streamlit', 'pandas', 'numpy', 'plotly', 
        'jieba', 'opencc-python-reimplemented'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package}")
    
    if missing_packages:
        print(f"\n⚠ 缺少依賴包: {missing_packages}")
        print("請運行: pip install " + " ".join(missing_packages))
        return False
    
    print("✅ 所有依賴已安裝")
    return True

def create_sample_data():
    """創建示例數據文件夾"""
    print("創建示例數據文件夾...")
    
    data_folder = Path("儒林外史_前15回")
    data_folder.mkdir(exist_ok=True)
    
    # 創建示例文件（實際使用時請替換為真實的15章內容）
    sample_content = """《儒林外史》示例章節內容
這裡放置真實的《儒林外史》前15章繁體中文文本
"""
    
    for i in range(1, 16):
        chinese_num = {1:'一',2:'二',3:'三',4:'四',5:'五',6:'六',7:'七',8:'八',9:'九',10:'十',11:'十一',12:'十二',13:'十三',14:'十四',15:'十五'}[i]
        filename = f"儒林外史_第{chinese_num}回.txt"
        file_path = data_folder / filename
        
        if not file_path.exists():
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(sample_content)
    
    print(f"✅ 示例文件夾創建在: {data_folder.absolute()}")

def show_menu():
    print("\n" + "=" * 60)
    print("    《儒林外史》地理分析系統")
    print("=" * 60)
    print("1. 運行地名分析（生成人物+地點數據）")
    print("2. 啟動可視化應用")
    print("3. 運行分析並啟動應用（完整流程）")
    print("4. 檢查依賴環境")
    print("5. 創建示例數據文件夾")
    print("6. 退出")
    print("=" * 60)
    
    choice = input("請選擇操作 (1-6): ").strip()
    return choice

def main():
    print("歡迎使用《儒林外史》地理分析系統！")
    
    while True:
        choice = show_menu()
        
        if choice == '1':
            success = run_location_analysis()
            if success:
                input("\n按回車鍵返回主菜單...")
            
        elif choice == '2':
            success = run_streamlit_app()
            if not success:
                input("\n按回車鍵返回主菜單...")
        
        elif choice == '3':
            if run_location_analysis():
                time.sleep(2)
                run_streamlit_app()
        
        elif choice == '4':
            check_dependencies()
            input("\n按回車鍵返回主菜單...")
        
        elif choice == '5':
            create_sample_data()
            input("\n按回車鍵返回主菜單...")
        
        elif choice == '6':
            print("\n感謝使用！再見！👋")
            break
            
        else:
            print("\n❌ 無效選擇，請重新輸入")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 程序已退出")
