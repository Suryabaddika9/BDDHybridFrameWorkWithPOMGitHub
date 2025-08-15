import time
from datetime import datetime

from behave import *
from selenium.webdriver.common.by import By

from utilities import EmailGeneratorWithTimeStamp
from utilities.EmailGeneratorWithTimeStamp import get_email_time_stamp


@given(u'I navigate to register page')
def step_impl(context):
    context.driver.find_element(By.XPATH, "//a[@title='My Account']").click()
    context.driver.find_element(By.LINK_TEXT, "Register").click()


@when(u'I enter below details into mandatory fields')
def step_impl(context):
    for row in context.table:
        context.driver.find_element(By.ID,"input-firstname").send_keys(row["first_name"])
        context.driver.find_element(By.ID, "input-lastname").send_keys(row["last_name"])
        timestamp_email = EmailGeneratorWithTimeStamp.get_email_time_stamp()
        context.driver.find_element(By.ID, "input-email").send_keys(timestamp_email)
        context.driver.find_element(By.ID, "input-telephone").send_keys(row["phone_number"])
        context.driver.find_element(By.ID,"input-password").send_keys(row["password"])
        context.driver.find_element(By.ID, "input-confirm").send_keys(row["password"])
        context.driver.find_element(By.XPATH,"//input[@type='checkbox']").click()


@when(u'I click on continue button')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//input[@type='submit']").click()
    time.sleep(2)

@then(u'Account should get created')
def step_impl(context):
    expected_text = "Your Account Has Been Created!"
    assert context.driver.find_element(By.XPATH,"//div[@id='content']/h1").text.__eq__(expected_text)

@when(u'I enter details into all fields')
def step_impl(context):
    for row in context.table:
        context.driver.find_element(By.ID, "input-firstname").send_keys(row["first_name"])
        context.driver.find_element(By.ID, "input-lastname").send_keys(row["last_name"])

        timestamp_email = EmailGeneratorWithTimeStamp.get_email_time_stamp()
        context.driver.find_element(By.ID, "input-email").send_keys(timestamp_email)
        context.driver.find_element(By.ID, "input-telephone").send_keys(row["phone_number"])
        context.driver.find_element(By.ID, "input-password").send_keys(row["password"])
        context.driver.find_element(By.ID, "input-confirm").send_keys(row["password"])
        #context.driver.find_element(By.XPATH,"//input[@type='radio'][@name='customer_group_id']").click()
        context.driver.find_element(By.XPATH, "//input[@type='checkbox']").click()

@when(u'I enter details into all fields except email field')
def step_impl(context):
    for row in context.table:
        context.driver.find_element(By.ID, "input-firstname").send_keys(row["first_name"])
        context.driver.find_element(By.ID, "input-lastname").send_keys(row["first_name"])
        context.driver.find_element(By.ID, "input-telephone").send_keys(row["phone_number"])
        context.driver.find_element(By.ID, "input-password").send_keys(row["password"])
        context.driver.find_element(By.ID, "input-confirm").send_keys(row["password"])
        context.driver.find_element(By.XPATH, "//input[@type='checkbox']").click()

@when(u'I enter existing email into email field')
def step_impl(context):
    context.driver.find_element(By.ID,"input-email").send_keys("suryabaddika12@gmail.com")

@then(u'Proper warning message informing about duplicate account should get displayed')
def step_impl(context):
    expected_warning_about_duplicate_account = "Warning: E-Mail Address is already registered!"
    assert context.driver.find_element(By.XPATH,"//div[@id='account-register']/div[1]").text.__contains__(expected_warning_about_duplicate_account)


@when(u'I dont enter anything into the fields')
def step_impl(context):
    context.driver.find_element(By.ID, "input-firstname").send_keys("")
    context.driver.find_element(By.ID, "input-lastname").send_keys("")
    context.driver.find_element(By.ID, "input-email").send_keys("")
    context.driver.find_element(By.ID, "input-telephone").send_keys("")
    context.driver.find_element(By.ID, "input-password").send_keys("")
    context.driver.find_element(By.ID, "input-confirm").send_keys("")
    context.driver.find_element(By.XPATH, "//input[@type='checkbox']").click()

@then(u'proper warning messages for every field should be displayed')
def step_impl(context):
    expected_privacy_warning = "Warning: You must agree to the Privacy Policy!"
    expected_firstname_warning = "First Name must be between 1 and 32 characters!"
    expected_lastname_warning = "Last Name must be between 1 and 32 characters!"
    expected_email_warning = "E-Mail Address does not appear to be valid!"
    expected_telephone_warning = "Telephone must be between 3 and 32 characters!"
    expected_password_warning = "Password must be between 4 and 20 characters!"

    assert context.driver.find_element(By.XPATH,"//div[@id='account-register']/div[1]").text.__contains__(expected_privacy_warning)
    assert context.driver.find_element(By.XPATH,"//input[@id='input-firstname']/following-sibling::div").text.__eq__(expected_firstname_warning)
    assert context.driver.find_element(By.XPATH,"//input[@id='input-lastname']/following-sibling::div").text.__eq__(expected_lastname_warning)
    assert context.driver.find_element(By.XPATH,"//input[@id='input-email']/following-sibling::div").text.__eq__(expected_email_warning)
    assert context.driver.find_element(By.XPATH,"//input[@id='input-telephone']/following-sibling::div").text.__eq__(expected_telephone_warning)
    assert context.driver.find_element(By.XPATH, "//input[@id='input-password']/following-sibling::div").text.__eq__(expected_password_warning)






