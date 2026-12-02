from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
import time

# 1. 크롬 브라우저 실행 및 창 최대화
driver = webdriver.Chrome()
driver.maximize_window()

# 2. 구글 트렌드(대한민국, 검색량순 정렬) 접속
url = "https://trends.google.co.kr/trending?geo=KR&sort=search-volume"
driver.get(url)

# 페이지 초기 로딩 대기 (3초)
time.sleep(3)

# 3. 키워드 목록(class="mZ3RIc") 로드 확인
wait = WebDriverWait(driver, 15)
keywords = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "mZ3RIc")))

results = []  # 수집한 결과를 담을 리스트

# 4. 상위 3개(1~3위) 키워드 순회하며 수집
for idx in range(3):
    # DOM 갱신에 따른 StaleElement 방지를 위해 매 반복마다 요소 재조회
    current_keywords = driver.find_elements(By.CLASS_NAME, "mZ3RIc")
    target = current_keywords[idx]
    keyword_text = target.text.strip()

    print(f"[{idx + 1}위] '{keyword_text}' 수집 중...")

    # 키워드 클릭 (우측 관련 기사 패널 열기)
    driver.execute_script("arguments[0].click();", target)

    # 우측 패널 및 관련 기사 로딩 대기 (3초)
    time.sleep(3)

    # 우측 패널에서 대표 기사 제목(QbLC8c)과 링크(xZCHj) 추출
    try:
        title_el = driver.find_element(By.CLASS_NAME, "QbLC8c")
        link_el = driver.find_element(By.CLASS_NAME, "xZCHj")

        article_title = title_el.text.strip()
        article_url = link_el.get_attribute("href")
    except Exception:
        article_title = "관련 기사 정보 없음"
        article_url = "URL 없음"

    results.append({
        "rank": idx + 1,
        "keyword": keyword_text,
        "title": article_title,
        "url": article_url
    })

# 브라우저 종료
driver.quit()

# 5. 수집한 결과를 텍스트 파일(.txt)로 저장
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
file_name = "trends_top3.txt"

with open(file_name, "w", encoding="utf-8") as f:
    f.write(f"=== 구글 트렌드 검색량 TOP 3 ({now} 기준) ===\n\n")
    for item in results:
        f.write(f"[{item['rank']}위] 키워드: {item['keyword']}\n")
        f.write(f" - 관련 기사: {item['title']}\n")
        f.write(f" - 기사 주소(URL): {item['url']}\n")
        f.write("-" * 60 + "\n")

print(f"\n수집 완료! '{file_name}' 파일에 저장되었습니다.")