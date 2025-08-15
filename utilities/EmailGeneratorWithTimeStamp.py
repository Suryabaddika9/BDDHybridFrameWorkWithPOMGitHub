from datetime import datetime


def get_email_time_stamp():
    timestamp = datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
    return "surya" + timestamp + "@gmail.com"