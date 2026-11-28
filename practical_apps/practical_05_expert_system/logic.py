"""Practical 5: rule-based computer troubleshooting expert system."""

RULES = [
    ({"no_power", "power_light_off"}, "Check the power cable and wall outlet."),
    ({"power_light_on", "screen_blank"}, "Check the monitor connection and brightness."),
    ({"slow", "many_apps"}, "Close unused applications and check startup programs."),
    ({"no_internet", "wifi_off"}, "Turn Wi-Fi on and reconnect to your network."),
    ({"no_internet", "wifi_on"}, "Restart the router, then check the network status."),
]


def diagnose(facts):
    return [advice for conditions, advice in RULES if conditions <= facts]


def main():
    print("Computer Troubleshooting Expert System")
    print("Enter symptoms separated by commas.")
    print("Options: no_power, power_light_off, power_light_on, screen_blank,")
    print("         slow, many_apps, no_internet, wifi_off, wifi_on")
    facts = {s.strip().lower() for s in input("Symptoms: ").split(",") if s.strip()}
    results = diagnose(facts)
    if results:
        for i, advice in enumerate(results, 1):
            print(f"Suggestion {i}: {advice}")
    else:
        print("No rule matched. Record the symptoms and ask a technician.")


if __name__ == "__main__":
    main()
