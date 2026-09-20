import pandas as pd
import re

def convert():
    # 讀取 x.csv，不事先跳行，交給後續邏輯判斷
    raw_df = pd.read_csv('x.csv', header=None)
    
    # 尋找包含「學號」或「Email」的行作為主標題行
    header_main_idx = -1
    for i, row in raw_df.iterrows():
        if '學號' in [str(x) for x in row]:
            header_main_idx = i
            break
            
    if header_main_idx == -1:
        print("Error: Could not find header row with '學號'")
        return

    # 主標題行與子標題行
    headers_main = raw_df.iloc[header_main_idx]
    headers_sub = raw_df.iloc[header_main_idx + 1]
    
    # 找出所有「缺席」欄位的索引
    absence_indices = [i for i, val in enumerate(headers_sub) if val == '缺席']
    
    # 學生資料從標題行結束後的下一行開始 (header_main_idx + 2)
    student_data = raw_df.iloc[header_main_idx + 2:]
    
    output_rows = []
    
    # 找出學號、姓名、Email 的欄位索引
    id_col = -1
    name_col = -1
    mail_col = -1
    for i, val in enumerate(headers_main):
        if val == '學號': id_col = i
        if val == '姓名': name_col = i
        if val == 'Email': mail_col = i
        
    for _, row in student_data.iterrows():
        # 如果學號為空，代表可能是結尾的備註行，跳過
        if pd.isna(row[id_col]) or str(row[id_col]).strip() == '' or str(row[id_col]) == 'nan':
            continue
            
        # 提取 ID (學號) - 轉換為整數再轉字串以去除 .0
        try:
            student_id = str(int(float(row[id_col])))
        except:
            student_id = str(row[id_col])
            
        # 提取姓名並清洗
        raw_name = str(row[name_col]).split('\n')[0]
        # 去除括號備註 (如果是同一個 line)
        clean_name = re.sub(r'\(.*?\)', '', raw_name).strip()
        
        # 提取 Email
        email = str(row[mail_col]).strip()
        
        # 統計所有缺席欄位中的 ✅ 數量
        absences = 0
        for idx in absence_indices:
            val = str(row[idx])
            if '✅' in val:
                absences += 1
                
        output_rows.append({
            'name': clean_name,
            'id': student_id,
            'mail': email,
            'attendance': absences
        })
    
    # 轉換成新的 DataFrame 並輸出
    output_df = pd.DataFrame(output_rows)
    output_df.to_csv('name_mail.csv', index=False)
    print(f"Successfully converted {len(output_rows)} students to name_mail.csv")

if __name__ == "__main__":
    convert()
