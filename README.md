# GPT1 Python Starter

你現在看到的是一個「給初學者」的 Python 練習專案。重點不是功能多，而是讓你一步步學會：
1) 看懂結構
2) 跑得起來
3) 改得動
4) 有測試保護

## 你先記住三個資料夾/檔案
- `src/app.py`：核心功能（加減乘除、打招呼）
- `src/main.py`：命令列入口（你在終端機輸入的指令會從這裡進來）
- `tests/`：測試（確認你改完沒有把舊功能弄壞）

## 第一次啟動（照抄即可）
1. 看 Python 版本（建議 3.10+）
   ```bash
   python3 --version
   ```
2. 看有哪些 CLI 指令
   ```bash
   python3 -m src.main -h
   ```
3. 跑幾個最常用範例
   ```bash
   python3 -m src.main greet 小明
   python3 -m src.main add 10 20
   python3 -m src.main sub 10 4
   python3 -m src.main mul 3 5
   python3 -m src.main div 8 2
   ```
4. 執行測試
   ```bash
   python3 -m unittest discover -s tests -p 'test_*.py'
   ```

## 這個專案怎麼讀（新手順序）
1. 先讀 `src/app.py`：看每個函式輸入/輸出是什麼
2. 再讀 `src/main.py`：看 CLI 如何把指令轉到函式
3. 最後讀 `tests/test_app.py`、`tests/test_main.py`：學怎麼驗證功能

## 接下來你可以做的練習（推薦）
- 練習 1：新增 `power(a, b)`，並加測試
- 練習 2：新增 `mod(a, b)`，處理 `b = 0` 的錯誤
- 練習 3：在 `main.py` 增加 `pow`、`mod` 子命令

## 你改程式時的最小流程
1. 先改一點點（例如加一個函式）
2. 跑測試
3. 測試過了再 commit

這樣你會很快養成工程實務習慣。
