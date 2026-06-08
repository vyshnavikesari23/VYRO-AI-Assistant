import pywhatkit

def send_whatsapp_message():

    # CHANGE NUMBER
    phone = "+919999999999"

    # MESSAGE
    message = "Hello from AI Assistant"

    # TIME
    hour = 22
    minute = 30

    pywhatkit.sendwhatmsg(
        phone,
        message,
        hour,
        minute
    )

    return "WhatsApp message scheduled"