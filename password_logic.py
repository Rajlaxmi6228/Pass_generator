
import string
import secrets


def generate_password(length, uppercase, lowercase,
                      numbers, symbols):

    character_groups = []

    if uppercase:
        character_groups.append(string.ascii_uppercase)

    if lowercase:
        character_groups.append(string.ascii_lowercase)

    if numbers:
        character_groups.append(string.digits)

    if symbols:
        character_groups.append(string.punctuation)

    # Check whether at least one option is selected
    if not character_groups:
        raise ValueError("Select at least one character type")

    # Check whether length can accommodate all selected types
    if length < len(character_groups):
        raise ValueError("Length is too short for selected options")

    # Select at least one character from every selected group
    password = [
        secrets.choice(group)
        for group in character_groups
    ]

    # Combine all selected character groups
    all_characters = "".join(character_groups)

    # Fill remaining password positions
    while len(password) < length:
        password.append(secrets.choice(all_characters))

    # Shuffle password characters securely
    secrets.SystemRandom().shuffle(password)

    return "".join(password)

