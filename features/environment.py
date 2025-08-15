import allure
from allure_commons.types import AttachmentType
from selenium import webdriver

from utilities import configreader


def before_scenario(context,driver):
    browser = configreader.read_configuration("basic info","browser")
    if browser == "chrome":
        context.driver = webdriver.Chrome()
    elif browser == "firefox":
        context.driver = webdriver.Firefox()
    elif browser == "edge":
        context.driver = webdriver.Edge()

    context.driver.get(configreader.read_configuration("basic info","url"))

def after_scenario(context,driver):
    context.driver.quit()

def after_step(context,step):
    if step.status == 'failed':
        allure.attach(context.driver.get_screenshot_as_png(),name="Failed_TC_screenshot",attachment_type=AttachmentType.PNG)