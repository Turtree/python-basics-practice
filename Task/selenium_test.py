from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# 1. 크롬 브라우저 실행
driver = webdriver.Chrome()

# 2. 구글 페이지 접속
driver.get("https://www.google.com")
time.sleep(2)  # 페이지 로딩 대기 (2초)

# 3. 검색창 찾아서 '파이썬 셀레니움' 입력 후 엔터
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("파이썬 셀레니움")
search_box.send_keys(Keys.RETURN)

# 4. 결과 확인을 위해 5초 유지 후 종료
time.sleep(5)
driver.quit()