# location_analyzer.py
import pandas as pd
import jieba
import re
from pathlib import Path
import json
import opencc

class RulinWaishiAnalyzer:
    def __init__(self):
        # 繁體中文地名列表（基於前15章內容）
        self.target_locations = [
            '浙江', '諸暨', '紹興', '杭州', '嘉興', '蕭山', '烏鎮', '湖州', '新市鎮',
            '山東', '汶上縣', '薛家集', '兗州府', '濟南',
            '江西', '南昌', '南贛',
            '京師', '北京',
            '廣東', '高要縣',
            '江寧', '南京'
        ]
        
        # 地理坐標（中國地圖範圍內）
        self.coordinates = {
            '浙江': {'lat': 29.0, 'lon': 120.0, 'modern_name': '浙江省'},
            '諸暨': {'lat': 29.7, 'lon': 120.2, 'modern_name': '紹興市諸暨市'},
            '紹興': {'lat': 30.0, 'lon': 120.6, 'modern_name': '紹興市'},
            '杭州': {'lat': 30.3, 'lon': 120.2, 'modern_name': '杭州市'},
            '嘉興': {'lat': 30.8, 'lon': 120.8, 'modern_name': '嘉興市'},
            '蕭山': {'lat': 30.2, 'lon': 120.3, 'modern_name': '杭州市蕭山區'},
            '烏鎮': {'lat': 30.7, 'lon': 120.5, 'modern_name': '嘉興市桐鄉烏鎮'},
            '湖州': {'lat': 30.9, 'lon': 120.1, 'modern_name': '湖州市'},
            '新市鎮': {'lat': 30.6, 'lon': 120.3, 'modern_name': '湖州市德清縣新市鎮'},
            '山東': {'lat': 36.0, 'lon': 118.0, 'modern_name': '山東省'},
            '汶上縣': {'lat': 35.7, 'lon': 116.5, 'modern_name': '濟寧市汶上縣'},
            '薛家集': {'lat': 35.7, 'lon': 116.5, 'modern_name': '濟寧市汶上縣薛家集'},
            '兗州府': {'lat': 35.6, 'lon': 116.8, 'modern_name': '濟寧市兗州區'},
            '濟南': {'lat': 36.7, 'lon': 117.0, 'modern_name': '濟南市'},
            '江西': {'lat': 28.0, 'lon': 116.0, 'modern_name': '江西省'},
            '南昌': {'lat': 28.7, 'lon': 115.9, 'modern_name': '南昌市'},
            '南贛': {'lat': 28.8, 'lon': 114.9, 'modern_name': '贛州市'},
            '京師': {'lat': 39.9, 'lon': 116.4, 'modern_name': '北京市'},
            '北京': {'lat': 39.9, 'lon': 116.4, 'modern_name': '北京市'},
            '廣東': {'lat': 23.5, 'lon': 113.0, 'modern_name': '廣東省'},
            '高要縣': {'lat': 23.0, 'lon': 112.4, 'modern_name': '肇慶市高要區'},
            '江寧': {'lat': 32.1, 'lon': 118.8, 'modern_name': '南京市'},
            '南京': {'lat': 32.1, 'lon': 118.8, 'modern_name': '南京市'}
        }
        
        # 主要人物列表（繁體）
        self.main_characters = {
            '王冕': ['王冕', '王元章'],
            '周進': ['周進', '周蕢軒', '周學道', '周司業'],
            '范進': ['范進', '范老爺', '范亞元'],
            '王惠': ['王惠', '王道尊', '王道臺'],
            '蘧太守': ['蘧太守', '蘧祐'],
            '蘧公子': ['蘧公子', '蘧景玉'],
            '蘧公孫': ['蘧公孫', '蘧駪夫'],
            '婁公子': ['婁公子', '婁三公子', '婁四公子'],
            '楊執中': ['楊執中', '楊允'],
            '魯編修': ['魯編修', '魯老先生'],
            '魯小姐': ['魯小姐'],
            '權勿用': ['權勿用', '權潛齋'],
            '荀玫': ['荀玫'],
            '梅玖': ['梅玖', '梅三相'],
            '嚴貢生': ['嚴貢生', '嚴大位', '嚴致中'],
            '嚴監生': ['嚴監生', '嚴致和'],
            '張靜齋': ['張靜齋', '張鄉紳'],
            '湯知縣': ['湯知縣', '湯奉'],
            '胡屠戶': ['胡屠戶', '胡老爹'],
            '秦老': ['秦老', '秦老爹'],
            '翟買辦': ['翟買辦', '翟頭翁'],
            '申祥甫': ['申祥甫', '申老爹'],
            '夏總甲': ['夏總甲', '夏老爹'],
            '鄒吉甫': ['鄒吉甫', '鄒老爹']
        }
        
        # 初始化jieba（添加所有地名和人物）
        for location in self.target_locations:
            jieba.add_word(location, freq=1000, tag='ns')
        for main_name, aliases in self.main_characters.items():
            for alias in aliases:
                jieba.add_word(alias, freq=2000, tag='nr')
        
        # 繁體詞典
        traditional_words = [
            '殿宇', '香火', '和尚', '新年', '正月初八', '龍燈', '菩薩', '琉璃燈', '鉛壺',
            '茶葉', '務農', '公事', '見節', '發作', '鄉村', '兗州府', '汶上縣', '薛家集',
            '觀音庵', '秀才', '舉人', '進士', '科舉', '知縣', '鄉紳', '屠戶', '買辦', '總甲',
            '監生', '貢生', '齋長', '書院', '衙門', '幕僚', '通政司', '翰林', '御史', '學道',
            '鹽店', '庵堂', '鄉村', '老爺', '少爺', '老太太', '員外', '知府', '道臺'
        ]
        for word in traditional_words:
            jieba.add_word(word, freq=500)
        
        # 簡繁轉換器
        self.converter = opencc.OpenCC('t2s')
    
    def analyze_first_15_chapters(self, input_folder=None, output_folder=None):
        """分析前15章"""
        # 修改这里：直接指定桌面路径
        if input_folder is None:
            input_folder = Path.home() / "Desktop" / "儒林外史_前15回"
        if output_folder is None:
            output_folder = Path.home() / "Desktop" / "儒林外史_分析结果"
        
        input_folder = Path(input_folder)
        output_folder = Path(output_folder)
        output_folder.mkdir(exist_ok=True)
        
        # 添加路径确认信息
        print(f"📁 输入文件夹: {input_folder.absolute()}")
        print(f"📁 输出文件夹: {output_folder.absolute()}")
        
        # 检查文件
        missing_files = []
        for chapter_num in range(1, 16):
            chinese_num = self._get_chinese_number(chapter_num)
            filename = f"儒林外史_第{chinese_num}回.txt"
            file_path = input_folder / filename
            
            if not file_path.exists():
                missing_files.append(filename)
                print(f"❌ 文件不存在: {file_path.absolute()}")
            else:
                print(f"✅ 找到文件: {filename}")
        
        if missing_files:
            print(f"❌ 缺失原文文件：{missing_files}")
            return None
        
        print("開始分析《儒林外史》前15回...")
        
        all_location_mentions = []
        character_location_relationships = []
        discovered_characters = set()
        
        for chapter_num in range(1, 16):
            chinese_num = self._get_chinese_number(chapter_num)
            filename = f"儒林外史_第{chinese_num}回.txt"
            file_path = input_folder / filename
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    text = f.read()
                
                # 添加内容检查
                print(f"第{chinese_num}回: 文件大小{len(text)}字符")
                if len(text) < 100:
                    print(f"  ⚠ 警告: 文件内容可能过短")
                
                # 提取地點提及
                location_mentions = self._extract_location_mentions(text, chapter_num)
                all_location_mentions.extend(location_mentions)
                
                # 分析人物-地點關係
                relationships, chapter_chars = self._analyze_character_location_relationships(text, chapter_num)
                character_location_relationships.extend(relationships)
                discovered_characters.update(chapter_chars)
                
                locations_found = list(set([mention['location'] for mention in location_mentions]))
                print(f"第{chinese_num}回: 地點{len(locations_found)}個，人物{len(chapter_chars)}個\n")
                
            except Exception as e:
                print(f"第{chinese_num}回分析錯誤: {str(e)}")
        
        # 生成結果
        results = self._create_analysis_results(all_location_mentions, character_location_relationships, discovered_characters)
        self._save_results(results, output_folder)
        
        return results
    
    def _get_chinese_number(self, number):
        chinese_numbers = {1:'一',2:'二',3:'三',4:'四',5:'五',6:'六',7:'七',8:'八',9:'九',10:'十',11:'十一',12:'十二',13:'十三',14:'十四',15:'十五'}
        return chinese_numbers.get(number, str(number))
    
    def _extract_location_mentions(self, text, chapter_num):
        """提取地點提及"""
        location_mentions = []
        
        # 改进的句子分割：考虑中文标点和段落
        sentences = re.split(r'[。！？；\n]', text)
        
        print(f"  调试: 第{chapter_num}章有{len(sentences)}个句子")
        
        sentence_count = 0
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) < 3:  # 降低长度限制
                continue
            
            sentence_count += 1
            found_locations = []
            for location in self.target_locations:
                if location in sentence:
                    found_locations.append(location)
                    location_mentions.append({
                        'location': location,
                        'sentence': sentence,
                        'chapter': chapter_num
                    })
            
            if found_locations:
                print(f"  句子{sentence_count}: 找到地点: {found_locations}")
                print(f"    内容: {sentence[:80]}...")
        
        print(f"  第{chapter_num}章有效句子{sentence_count}个，找到{len(location_mentions)}个地点提及")
        return location_mentions
    
    def _analyze_character_location_relationships(self, text, chapter_num):
        """分析人物-地點關係"""
        relationships = []
        discovered_in_chapter = set()
        
        # 改进的段落分割
        paragraphs = re.split(r'[。！？；\n]', text)
        
        paragraph_count = 0
        for paragraph in paragraphs:
            paragraph = paragraph.strip()
            if len(paragraph) < 5:  # 降低长度限制
                continue
            
            paragraph_count += 1
            
            # 匹配人物
            matched_chars = set()
            for main_name, aliases in self.main_characters.items():
                for alias in aliases:
                    if alias in paragraph:
                        matched_chars.add(main_name)
            
            # 匹配地點
            found_locations = [loc for loc in self.target_locations if loc in paragraph]
            
            # 建立關聯
            if found_locations and matched_chars:
                for location in found_locations:
                    for char in matched_chars:
                        relationships.append({
                            'character': char,
                            'location': location,
                            'chapter': chapter_num,
                            'sentence': paragraph[:100] + '...' if len(paragraph) > 100 else paragraph
                        })
            
            discovered_in_chapter.update(matched_chars)
        
        print(f"  第{chapter_num}章分析{paragraph_count}个段落，找到人物{len(discovered_in_chapter)}个")
        return relationships, discovered_in_chapter
    
    def _create_analysis_results(self, location_mentions, relationships, discovered_characters):
        """創建分析結果"""
        location_df = pd.DataFrame(location_mentions)
        
        # 地點統計
        if not location_df.empty:
            location_summary = location_df['location'].value_counts().reset_index()
            location_summary.columns = ['location', 'count']
        else:
            location_summary = pd.DataFrame(columns=['location', 'count'])
        
        # 補充坐標信息
        location_summary['lat'] = location_summary['location'].map(lambda x: self.coordinates.get(x, {}).get('lat', 0))
        location_summary['lon'] = location_summary['location'].map(lambda x: self.coordinates.get(x, {}).get('lon', 0))
        location_summary['modern_name'] = location_summary['location'].map(lambda x: self.coordinates.get(x, {}).get('modern_name', x))
        
        # 地點-章節關聯
        location_chapters = {}
        for _, row in location_df.iterrows():
            location = row['location']
            chapter = row['chapter']
            if location not in location_chapters:
                location_chapters[location] = set()
            location_chapters[location].add(chapter)
        
        location_summary['chapters'] = location_summary['location'].map(lambda x: sorted(list(location_chapters.get(x, []))))
        
        # 地點-人物關聯
        relationship_df = pd.DataFrame(relationships)
        location_characters = {}
        if not relationship_df.empty:
            for _, row in relationship_df.iterrows():
                location = row['location']
                character = row['character']
                if location not in location_characters:
                    location_characters[location] = set()
                location_characters[location].add(character)
        
        location_summary['characters'] = location_summary['location'].map(lambda x: list(location_characters.get(x, [])))
        
        # 人物軌跡
        character_trajectories = {}
        for character in discovered_characters:
            character_relationships = relationship_df[relationship_df['character'] == character]
            if not character_relationships.empty:
                trajectories = []
                for _, row in character_relationships.iterrows():
                    trajectories.append({
                        'location': row['location'],
                        'chapter': row['chapter'],
                        'sentence': row['sentence'],
                        'lat': self.coordinates.get(row['location'], {}).get('lat', 0),
                        'lon': self.coordinates.get(row['location'], {}).get('lon', 0)
                    })
                # 按章節排序
                trajectories.sort(key=lambda x: x['chapter'])
                character_trajectories[character] = trajectories
        
        return {
            'location_data': location_df,
            'location_summary': location_summary,
            'relationship_data': relationship_df,
            'character_trajectories': character_trajectories,
            'discovered_characters': sorted(list(discovered_characters))
        }
    
    def _save_results(self, results, output_folder):
        """保存結果"""
        results['location_data'].to_csv(output_folder / "location_data.csv", index=False, encoding='utf-8-sig')
        results['location_summary'].to_csv(output_folder / "location_summary.csv", index=False, encoding='utf-8-sig')
        results['relationship_data'].to_csv(output_folder / "relationship_data.csv", index=False, encoding='utf-8-sig')
        
        with open(output_folder / "character_trajectories.json", 'w', encoding='utf-8') as f:
            json.dump(results['character_trajectories'], f, ensure_ascii=False, indent=2)
        
        with open(output_folder / "discovered_characters.json", 'w', encoding='utf-8') as f:
            json.dump(results['discovered_characters'], f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    analyzer = RulinWaishiAnalyzer()
    results = analyzer.analyze_first_15_chapters()
