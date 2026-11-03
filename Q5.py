# Q5. Notification Dispatcher | Polymorphism - Beginner
# Demonstrates: method overriding, common interface, runtime polymorphism

class EmailNotification:
    def send(self, message):
        print(f"  [Email]    Sending email -> '{message}'")


class SMSNotification:
    def send(self, message):
        print(f"  [SMS]      Sending SMS  -> '{message}'")


class PushNotification:
    def send(self, message):
        print(f"  [Push]     Sending push notification -> '{message}'")


# Extension: Added WITHOUT modifying notify_all()
class WhatsAppNotification:
    def send(self, message):
        print(f"  [WhatsApp] Sending WhatsApp message  -> '{message}'")


def notify_all(notifications, message):
    """
    Single dispatcher that works with ANY notification object that has send().
    This is where polymorphism occurs:
      - Each object in 'notifications' may be a different class.
      - Python calls the correct send() at runtime based on the actual type.
      - notify_all() does NOT need to know the concrete class — only the interface.
    """
    print(f"\n  Dispatching to {len(notifications)} channel(s):")
    for notification in notifications:
        notification.send(message)


# ── Test Cases ──────────────────────────────────────────────────────────────
print("=" * 60)
print("  Q5 - Notification Dispatcher")
print("=" * 60)

channels = [
    EmailNotification(),
    SMSNotification(),
    PushNotification(),
]

print("\n[Test 1] Dispatching without WhatsApp")
notify_all(channels, "Your order has been shipped!")

# Extension: add WhatsApp without touching notify_all
channels.append(WhatsAppNotification())

print("\n[Test 2] Dispatching with WhatsApp (extension added)")
notify_all(channels, "Flash sale — 50% off tonight!")

print("\n[Explanation]")
print("  Polymorphism occurs inside notify_all().")
print("  The same call  notification.send(message)  resolves to a different")
print("  method body at runtime depending on the actual type of 'notification'.")
print("  New notification types can be added with zero changes to the dispatcher.")

print("=" * 60)
