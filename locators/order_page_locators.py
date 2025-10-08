from selenium.webdriver.common.by import By

class OrderPageLocators:
   
    # Поля формы - Шаг 1
    INPUT_FIRST_NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    INPUT_LAST_NAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    INPUT_ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    INPUT_METRO_STATION = (By.XPATH, "//input[@placeholder='* Станция метро']")
    INPUT_PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    
    # Станции метро
    METRO_STATION_OPTION = (By.CLASS_NAME, "select-search__option")  # Опции станций метро
    METRO_STATION_KRASNOSELSKAYA = (By.XPATH, "//div[contains(@class, 'select-search__option') and text()='Красносельская']")
    METRO_STATION_ROKOSSOVSKY = (By.XPATH, "//div[contains(@class, 'select-search__option') and text()='Бульвар Рокоссовского']")
    
    # Кнопка "Далее"
    BUTTON_NEXT = (By.XPATH, "//button[text()='Далее']")
    
    # Поля формы - Шаг 2
    INPUT_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    DATE_PICKER_TODAY = (By.XPATH, "//div[contains(@class, 'react-datepicker__day--today')]")
    RENTAL_PERIOD_OPTION = (By.XPATH, "//div[@class='Dropdown-option']")  # Общий локатор для всех опций
    INPUT_RENTAL_PERIOD = (By.XPATH, "//div[contains(@class, 'Dropdown-placeholder') and text()='* Срок аренды']")
    RENTAL_PERIOD_1_DAY = (By.XPATH, "//div[contains(@class, 'Dropdown-option') and text()='сутки']")
    RENTAL_PERIOD_2_DAY = (By.XPATH, "//div[contains(@class, 'Dropdown-option') and text()='двое суток']")
    
    # Цвет самоката
    CHECKBOX_BLACK = (By.XPATH, "//input[@id='black']")
    CHECKBOX_GREY = (By.XPATH, "//input[@id='grey']")
    
    # Комментарий
    INPUT_COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    
    # Кнопка "Заказать" на второй странице
    BUTTON_ORDER = (By.XPATH, "//button[contains(@class, 'Button_Middle') and text()='Заказать']")
    
    # Всплывающее окно подтверждения
    ORDER_CONFIRM_MODAL = (By.XPATH, "//div[contains(@class, 'Order_Modal__YZ-d3')]")
    BUTTON_CONFIRM_YES = (By.XPATH, "//button[text()='Да']")
    BUTTON_CONFIRM_NO = (By.XPATH, "//button[text()='Нет']")
    
    # Окно успешного заказа
    ORDER_SUCCESS_HEADER = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader__3FDaJ') and contains(text(), 'Заказ оформлен')]")
    BUTTON_VIEW_STATUS = (By.XPATH, "//button[text()='Посмотреть статус']")
    
    
    
  
