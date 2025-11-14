def check_gnome_favorite_apps(apps_str: str, rule):
    # parse the string like "['thunderbird.desktop', 'vim.desktop', 'google-chrome.desktop']"
    # to a list of strings
    apps = eval(apps_str)

    expected_apps = rule["expected"]

    if len(apps) != len(expected_apps):
        return 0

    if set(apps) == set(expected_apps):
        return 1
    else:
        return 0


def is_utc_0(timedatectl_output):
    """
    Format as:
    Local time: Thu 2024-01-25 12:56:06 WET
           Universal time: Thu 2024-01-25 12:56:06 UTC
                 RTC time: Thu 2024-01-25 12:56:05
                Time zone: Atlantic/Faroe (WET, +0000)
System clock synchronized: yes
              NTP service: inactive
          RTC in local TZ: no
    """

    utc_line = timedatectl_output.split("\n")[3]

    if utc_line.endswith("+0000)"):
        return 1
    else:
        return 0


def check_text_enlarged(scaling_factor_str):
    scaling_factor = float(scaling_factor_str)
    if scaling_factor > 1.0:
        return 1
    else:
        return 0


def check_moved_jpgs(directory_list, rule):
    expected_jpgs = rule["expected"]
    moved_jpgs = [node['name'] for node in directory_list['children']]

    if len(moved_jpgs) != len(expected_jpgs):
        return 0

    if set(moved_jpgs) == set(expected_jpgs):
        return 1
    else:
        return 0


def is_in_vm_clickboard(config, terminal_output):
    print("terminal_output: ")
    print(terminal_output)
    print("config: ")
    print(config)
    expected_results = config["expected"]
    # check if terminal_output has expected results
    if not isinstance(expected_results, list):
        return 1 if expected_results in terminal_output else 0
    else:
        return 1 if all(result in terminal_output for result in expected_results) else 0


def check_high_contrast_theme(command_output: str, rule) -> float:
    """
    Check if high contrast theme is enabled in GNOME.
    
    Args:
        command_output: Output from gsettings command checking high-contrast setting
        rule: Dictionary containing expected boolean result under 'expected'
    """
    if command_output is None:
        return 0.0

    output_clean = command_output.strip().lower()

    if output_clean in ["1", "true", "yes"]:
        is_enabled = True
    elif output_clean in ["0", "false", "no", ""]:
        is_enabled = False
    else:
        try:
            is_enabled = int(output_clean) > 0
        except ValueError:
            is_enabled = False

    expected = bool(rule.get("expected", True))
    return 1.0 if is_enabled == expected else 0.0


def check_natural_scrolling(command_output: str, rule) -> float:
    """
    Check if natural scrolling setting matches the expected value.
    """
    if command_output is None:
        return 0.0

    output_clean = command_output.strip().lower()

    if output_clean in ["true", "1", "yes"]:
        is_enabled = True
    elif output_clean in ["false", "0", "no", ""]:
        is_enabled = False
    else:
        try:
            is_enabled = int(output_clean) > 0
        except ValueError:
            is_enabled = False

    expected = bool(rule.get("expected", True))
    return 1.0 if is_enabled == expected else 0.0


def check_keyboard_repeat_delay(command_output: str, rule) -> float:
    """
    Check if keyboard repeat delay is less than or equal to expected value.
    """
    if command_output is None:
        return 0.0

    output_clean = command_output.strip()

    try:
        delay_value = int(output_clean)
    except ValueError:
        return 0.0

    expected_value = int(rule.get("expected_value", delay_value))
    comparison = rule.get("comparison", "equal")

    if comparison == "equal":
        return 1.0 if delay_value == expected_value else 0.0
    elif comparison == "less_or_equal":
        return 1.0 if delay_value <= expected_value else 0.0
    elif comparison == "greater_or_equal":
        return 1.0 if delay_value >= expected_value else 0.0

    return 0.0
