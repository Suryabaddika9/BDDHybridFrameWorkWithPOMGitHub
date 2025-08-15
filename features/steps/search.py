import time

from behave import *
from selenium.webdriver.common.by import By


@given(u'I got navigated to Home Page')
def step_impl(context):
    expected_title = "Your Store"
    assert context.driver.title.__eq__(expected_title)


@when(u'I enter valid product into the search box field')
def step_impl(context):
    context.driver.find_element(By.NAME,"search").send_keys("HP")
    time.sleep(3)


@when(u'I Click on Search Button')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//button[@type='button'][@class='btn btn-default btn-lg']").click()


@then(u'Valid Product should get displayed in search result')
def step_impl(context):
    assert context.driver.find_element(By.LINK_TEXT,"HP LP3065").is_displayed()

@when(u'I enter Invalid product into the search box field')
def step_impl(context):
    context.driver.find_element(By.NAME,"search").send_keys("Honda")


@then(u'Proper warning message should get displayed in Search Results')
def step_impl(context):
    expected_warning_message = "There is no product that matches the search criteria."
    assert context.driver.find_element(By.XPATH,"//input[@id='button-search']/following-sibling::p").text.__eq__(expected_warning_message)

@when(u'I dont enter any product into the search box field')
def step_impl(context):
    context.driver.find_element(By.NAME,"search").send_keys("")

