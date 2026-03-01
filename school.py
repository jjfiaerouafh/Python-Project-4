#SCHOOL NOTIFICATION SYSTEM
# Base Class
class Notification:
    def send_message(self):
        print("Sending a general notification.")
# Subclass 1
class EmailNotification(Notification):
    def send_message(self):
        print("Sending notification via Email.")
        print("Subject: Exam Reminder")
        print("Please check your email inbox.")
# Subclass 2
class SMSNotification(Notification):
    def send_message(self):
        print("Sending notification via SMS.")
        print("Message: Exam starts tomorrow at 9 AM.")
# Subclass 3
class AppNotification(Notification):
    def send_message(self):
        print("Sending notification via Mobile App.")
        print("Push Notification: Assignment deadline today!")
# Polymorphism Demonstration
def notify_user(notification_type):
    notification_type.send_message()
# Creating Objects
email = EmailNotification()
sms = SMSNotification()
app = AppNotification()
# Calling Same Method with Different Objects
notify_user(email)
print()
notify_user(sms)
print()
notify_user(app)