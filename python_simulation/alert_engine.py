def get_alert_level(fill_percent):
    """
    Determines alert level based on bin fill percentage
    """

    if fill_percent < 50:
        return "NORMAL"
    elif fill_percent < 80:
        return "WARNING"
    else:
        return "CRITICAL"
    
def trigger_actions(alert_level):
    """
    Simulates LED + buzzer behavior
    """

    if alert_level == "NORMAL":
        return "Green LED ON | Buzzer OFF"

    elif alert_level == "WARNING":
        return "Yellow LED ON | Buzzer OFF"

    else:
        return "Red LED ON | BUZZER ON (ALERT!)"