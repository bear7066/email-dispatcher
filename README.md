# 自動寄送 Script

這個程式會從 `xxx.xlsx` 檔案中讀取學生資料（姓名、Email、學號、缺席次數），並透過 Gmail 帳號自動寄送個人化的出缺席通知信。

## 如何使用

### 1. 安裝套件

```bash
pip install pandas
```

### 2. 設定 Gmail 帳號與密碼

```python
GMAIL_ADDRESS = "xxx@gmail.com"  # <-- 請替換成您的 GMAIL 地址
GMAIL_APP_PASSWORD = "xxx"  # <-- 請替換成您的 GMAIL 應用程式密碼
```

#### 如何產生應用程式密碼？

1.  點擊此連結 [link](https://myaccount.google.com/apppasswords)。
2.  獲得 16 碼的 Gmail APP 密碼。

### 3. 準備您的資料，目前僅供 ```.xlsx```

以下是範例：

- `name`: 學生姓名
- `email`: 學生的電子郵件地址
- `id`: 學生學號
- `attendence`: 缺席次數

### 4. 執行

```bash
python send_emails.py
```

### 5. 匯入您的 ```.xlsx``` 並客製化成您需要的信件，若需要服務請洽 kidflash7011@gmail.com