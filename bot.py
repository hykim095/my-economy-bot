import yfinance as yf
import requests
from datetime import datetime

# ==========================================
# 1. 텔레그램 설정 (여기를 본인 것으로 수정!)
# ==========================================
TELEGRAM_TOKEN = "8572626859:AAGAWEeC9nsePvElsQkllVGcHTPNhgYw7SA" 
CHAT_ID = "8543800883" 

def get_economic_data():
    data_list = {
        "미 10년물 국채금리": "^TNX",
        "원/달러 환율": "USDKRW=X",
        "금 선물가": "GC=F"
    }
    msg = f"📅 {datetime.now().strftime('%Y-%m-%d')} 경제 브리핑\n\n"
    for name, ticker in data_list.items():
        try:
            price = yf.Ticker(ticker).history(period="1d")['Close'].iloc[-1]
            unit = "%" if "금리" in name else "원" if "환율" in name else "$"
            msg += f"• {name}: {price:.2f}{unit}\n"
        except:
            msg += f"• {name}: 조회 실패\n"
    return msg

def send_to_telegram(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text}
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print("✅ 텔레그램으로 메시지를 보냈습니다!")
        else:
            print(f"❌ 전송 실패: {response.text}")
    except Exception as e:
        print(f"❌ 접속 에러: {e}")

if __name__ == "__main__":
    content = get_economic_data()
    send_to_telegram(content)
