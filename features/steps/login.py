

from behave import *
from selenium.webdriver.common.by import By

from utilities import EmailGeneratorWithTimeStamp


@given(u'I navigate to login page')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//a[@title='My Account']").click()
    context.driver.find_element(By.LINK_TEXT,"Login").click()


@when(u'I enter valid email address and valid password into the fields')
def step_impl(context):
    context.driver.find_element(By.ID,"input-email").send_keys("suryabaddika12@gmail.com")
    context.driver.find_element(By.ID,"input-password").send_keys("Surya690@")


@when(u'I click on the Login button')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//input[@type='submit']").click()


@then(u'I should get logged in')
def step_impl(context):
    assert context.driver.find_element(By.LINK_TEXT,"Edit your account information").is_displayed()


@when(u'I enter Invalid email address and valid password into the fields')
def step_impl(context):

    timestamp_email = EmailGeneratorWithTimeStamp.get_email_time_stamp()
    context.driver.find_element(By.ID,"input-email").send_keys(timestamp_email)
    context.driver.find_element(By.ID, "input-password").send_keys("Surya690@")


@then(u'Proper warning message should get displayed')
def step_impl(context):
    expected_warning_message = "Warning: No match for E-Mail Address and/or Password."
    assert context.driver.find_element(By.XPATH,"//div[@id='account-login']/div[1]").text.__contains__(expected_warning_message)


@when(u'I enter valid email address and Invalid password into the fields')
def step_impl(context):
    context.driver.find_element(By.ID, "input-email").send_keys("suryabaddika12@gmail.com")
    context.driver.find_element(By.ID, "input-password").send_keys("Surya690@344567")


@when(u'I enter Invalid email address and Invalid password into the fields')
def step_impl(context):
    timestamp_email = EmailGeneratorWithTimeStamp.get_email_time_stamp()
    context.driver.find_element(By.ID, "input-email").send_keys(timestamp_email)
    context.driver.find_element(By.ID, "input-password").send_keys("Surya690@78990987")


@when(u'I dont enter anything into email and password fields')
def step_impl(context):
    context.driver.find_element(By.ID, "input-email").send_keys("")
    context.driver.find_element(By.ID, "input-password").send_keys("")
