from selenium.webdriver.common.by import By

class MainPageLocators:
    
    # FAQ секция
    FAQ_SECTION = (By.XPATH, "//div[@class='Home_SubHeader__zwi_E' and text()='Вопросы о важном']")
    
    # Вопросы FAQ
    QUESTION_COST_AND_PAYMENT = (By.XPATH, "//div[@id='accordion__heading-0']")
    ANSWER_COST_AND_PAYMENT = (By.XPATH, "//div[@id='accordion__panel-0']//p[text()='Сутки — 400 рублей. Оплата курьеру — наличными или картой.']")
    
    QUESTION_MULTIPLE_SCOOTERS = (By.XPATH, "//div[@id='accordion__heading-1']")
    ANSWER_MULTIPLE_SCOOTERS = (By.XPATH, "//div[@id='accordion__panel-1']//p[text()='Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.']")
    
    QUESTION_RENTAL_TIME = (By.XPATH, "//div[@id='accordion__heading-2']")
    ANSWER_RENTAL_TIME = (By.XPATH, "//div[@id='accordion__panel-2']//p[text()='Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.']")
    
    QUESTION_TODAY_ORDER = (By.XPATH, "//div[@id='accordion__heading-3']")
    ANSWER_TODAY_ORDER = (By.XPATH, "//div[@id='accordion__panel-3']//p[text()='Только начиная с завтрашнего дня. Но скоро станем расторопнее.']")
    
    QUESTION_EXTEND_OR_RETURN = (By.XPATH, "//div[@id='accordion__heading-4']")
    ANSWER_EXTEND_OR_RETURN = (By.XPATH, "//div[@id='accordion__panel-4']//p[text()='Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.']")
    
    QUESTION_CHARGER = (By.XPATH, "//div[@id='accordion__heading-5']")
    ANSWER_CHARGER =  (By.XPATH, "//div[@id='accordion__panel-5']//p[text()='Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.']")
    
    QUESTION_CANCEL_ORDER = (By.XPATH, "//div[@id='accordion__heading-6']")
    ANSWER_CANCEL_ORDER = (By.XPATH, "//div[@id='accordion__panel-6']//p[text()='Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.']")
    
    QUESTION_OUTSIDE_MKAD = (By.XPATH, "//div[@id='accordion__heading-7']")
    ANSWER_OUTSIDE_MKAD = (By.XPATH, "//div[@id='accordion__panel-7']//p[text()='Да, обязательно. Всем самокатов! И Москве, и Московской области.']")
    
    # Общие для главной страницы
    
    ORDER_BUTTON_HEADER = (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and text()='Заказать']")
    ORDER_BUTTON_MIDDLE = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")
    
    LOGO_SAMOKAT = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
    LOGO_YANDEX = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex__3TSOI')]")